from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT = BASE_DIR / "data" / "input" / "sales_sample.csv"
DEFAULT_OUTPUT = BASE_DIR / "data" / "output" / "sales_report.xlsx"


def load_dataset(input_path: Path) -> pd.DataFrame:
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    suffix = input_path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(input_path)
    elif suffix in {".xlsx", ".xls"}:
        df = pd.read_excel(input_path)
    else:
        raise ValueError("Unsupported file format. Use .csv, .xlsx or .xls")

    required_columns = {
        "order_id",
        "order_date",
        "region",
        "salesperson",
        "product",
        "category",
        "quantity",
        "unit_price",
        "status",
    }
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    df["order_date"] = pd.to_datetime(df["order_date"])
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce").fillna(0)
    df["total_sales"] = df["quantity"] * df["unit_price"]
    df["month"] = df["order_date"].dt.strftime("%Y-%m")
    return df


def build_summary_tables(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    paid_df = df[df["status"].str.lower() == "paid"].copy()

    sales_by_region = (
        paid_df.groupby("region", as_index=False)["total_sales"]
        .sum()
        .sort_values("total_sales", ascending=False)
    )

    sales_by_category = (
        paid_df.groupby("category", as_index=False)["total_sales"]
        .sum()
        .sort_values("total_sales", ascending=False)
    )

    monthly_sales = (
        paid_df.groupby("month", as_index=False)["total_sales"]
        .sum()
        .sort_values("month")
    )

    salesperson_ranking = (
        paid_df.groupby("salesperson", as_index=False)
        .agg(total_sales=("total_sales", "sum"), orders=("order_id", "count"))
        .sort_values("total_sales", ascending=False)
    )

    return {
        "sales_by_region": sales_by_region,
        "sales_by_category": sales_by_category,
        "monthly_sales": monthly_sales,
        "salesperson_ranking": salesperson_ranking,
    }


def create_chart_images(tables: dict[str, pd.DataFrame], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    region = tables["sales_by_region"]
    plt.figure(figsize=(9, 5))
    plt.bar(region["region"], region["total_sales"])
    plt.title("Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(output_dir / "sales_by_region.png", dpi=160)
    plt.close()

    monthly = tables["monthly_sales"]
    plt.figure(figsize=(9, 5))
    plt.plot(monthly["month"], monthly["total_sales"], marker="o")
    plt.title("Monthly Sales")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(output_dir / "monthly_sales.png", dpi=160)
    plt.close()


def write_excel_report(df: pd.DataFrame, tables: dict[str, pd.DataFrame], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Raw Data")
        tables["sales_by_region"].to_excel(writer, index=False, sheet_name="Sales by Region")
        tables["sales_by_category"].to_excel(writer, index=False, sheet_name="Sales by Category")
        tables["monthly_sales"].to_excel(writer, index=False, sheet_name="Monthly Sales")
        tables["salesperson_ranking"].to_excel(writer, index=False, sheet_name="Salesperson Ranking")

    wb = load_workbook(output_path)
    create_dashboard_sheet(wb, df, tables)
    format_workbook(wb)
    add_excel_charts(wb)
    wb.save(output_path)


def create_dashboard_sheet(wb, df: pd.DataFrame, tables: dict[str, pd.DataFrame]) -> None:
    if "Dashboard" in wb.sheetnames:
        del wb["Dashboard"]
    ws = wb.create_sheet("Dashboard", 0)

    paid_df = df[df["status"].str.lower() == "paid"]
    total_revenue = paid_df["total_sales"].sum()
    total_orders = len(paid_df)
    average_ticket = total_revenue / total_orders if total_orders else 0
    canceled_orders = len(df[df["status"].str.lower() == "canceled"])

    ws["A1"] = "Sales Automation Report"
    ws["A2"] = "Generated automatically with Python"

    metrics = [
        ("Total Revenue", total_revenue),
        ("Paid Orders", total_orders),
        ("Average Ticket", average_ticket),
        ("Canceled Orders", canceled_orders),
    ]

    start_col = 1
    for index, (label, value) in enumerate(metrics):
        col = start_col + index * 2
        ws.cell(row=4, column=col, value=label)
        ws.cell(row=5, column=col, value=value)

    ws["A8"] = "Top Regions"
    for row_idx, row in enumerate(tables["sales_by_region"].itertuples(index=False), start=9):
        ws.cell(row=row_idx, column=1, value=row.region)
        ws.cell(row=row_idx, column=2, value=row.total_sales)

    ws["D8"] = "Monthly Sales"
    for row_idx, row in enumerate(tables["monthly_sales"].itertuples(index=False), start=9):
        ws.cell(row=row_idx, column=4, value=row.month)
        ws.cell(row=row_idx, column=5, value=row.total_sales)


def format_workbook(wb) -> None:
    header_fill = PatternFill("solid", fgColor="E8F1F8")
    title_fill = PatternFill("solid", fgColor="D9EAF7")
    metric_fill = PatternFill("solid", fgColor="F5F8FA")
    border = Border(bottom=Side(style="thin", color="D9E2EC"))

    for ws in wb.worksheets:
        ws.freeze_panes = "A2"
        for row in ws.iter_rows():
            for cell in row:
                cell.font = Font(name="Calibri", size=11)
                cell.alignment = Alignment(vertical="center")

        for cell in ws[1]:
            cell.font = Font(name="Calibri", size=11, bold=True, color="1F2933")
            cell.fill = header_fill
            cell.border = border

        for col in ws.columns:
            max_length = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                value = "" if cell.value is None else str(cell.value)
                max_length = max(max_length, len(value))
            ws.column_dimensions[col_letter].width = min(max(max_length + 2, 12), 28)

        for row in ws.iter_rows():
            for cell in row:
                if isinstance(cell.value, float):
                    cell.number_format = 'R$ #,##0.00'
                elif isinstance(cell.value, int) and "order" not in str(ws.cell(row=1, column=cell.column).value).lower():
                    cell.number_format = '#,##0'

    dashboard = wb["Dashboard"]
    dashboard.freeze_panes = "A8"
    dashboard.merge_cells("A1:H1")
    dashboard.merge_cells("A2:H2")
    dashboard["A1"].font = Font(name="Calibri", size=20, bold=True, color="1F2933")
    dashboard["A2"].font = Font(name="Calibri", size=12, color="52616B")
    dashboard["A1"].fill = title_fill
    dashboard["A2"].fill = title_fill

    for cell_ref in ["A4", "C4", "E4", "G4"]:
        dashboard[cell_ref].font = Font(name="Calibri", size=11, bold=True, color="52616B")
        dashboard[cell_ref].fill = metric_fill
    for cell_ref in ["A5", "C5", "E5", "G5"]:
        dashboard[cell_ref].font = Font(name="Calibri", size=16, bold=True, color="1F2933")
        dashboard[cell_ref].fill = metric_fill
        dashboard[cell_ref].number_format = 'R$ #,##0.00'

    dashboard["C5"].number_format = '#,##0'
    dashboard["G5"].number_format = '#,##0'

    for cell_ref in ["A8", "D8"]:
        dashboard[cell_ref].font = Font(name="Calibri", size=13, bold=True, color="1F2933")
        dashboard[cell_ref].fill = header_fill


def add_excel_charts(wb) -> None:
    dashboard = wb["Dashboard"]

    region_rows = dashboard.max_row
    chart = BarChart()
    chart.title = "Revenue by Region"
    chart.y_axis.title = "Revenue"
    chart.x_axis.title = "Region"
    data = Reference(dashboard, min_col=2, min_row=9, max_row=13)
    cats = Reference(dashboard, min_col=1, min_row=9, max_row=13)
    chart.add_data(data, titles_from_data=False)
    chart.set_categories(cats)
    chart.height = 7
    chart.width = 12
    dashboard.add_chart(chart, "A15")

    line = LineChart()
    line.title = "Monthly Revenue"
    line.y_axis.title = "Revenue"
    line.x_axis.title = "Month"
    data = Reference(dashboard, min_col=5, min_row=9, max_row=11)
    cats = Reference(dashboard, min_col=4, min_row=9, max_row=11)
    line.add_data(data, titles_from_data=False)
    line.set_categories(cats)
    line.height = 7
    line.width = 12
    dashboard.add_chart(line, "D15")


def run_cli(input_file: str | None, output_file: str | None) -> None:
    input_path = Path(input_file) if input_file else DEFAULT_INPUT
    output_path = Path(output_file) if output_file else DEFAULT_OUTPUT
    df = load_dataset(input_path)
    tables = build_summary_tables(df)
    write_excel_report(df, tables, output_path)
    create_chart_images(tables, output_path.parent)
    print(f"Report generated successfully: {output_path}")


def run_tkinter() -> None:
    import tkinter as tk
    from tkinter import filedialog, messagebox

    def select_input():
        file_path = filedialog.askopenfilename(filetypes=[("Spreadsheet files", "*.csv *.xlsx *.xls")])
        input_var.set(file_path)

    def select_output():
        file_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel files", "*.xlsx")])
        output_var.set(file_path)

    def generate():
        try:
            run_cli(input_var.get(), output_var.get())
            messagebox.showinfo("Success", "Report generated successfully.")
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    root = tk.Tk()
    root.title("Python Excel Report Automation")
    root.geometry("620x220")

    input_var = tk.StringVar(value=str(DEFAULT_INPUT))
    output_var = tk.StringVar(value=str(DEFAULT_OUTPUT))

    tk.Label(root, text="Input file").pack(anchor="w", padx=16, pady=(16, 4))
    tk.Entry(root, textvariable=input_var, width=80).pack(padx=16)
    tk.Button(root, text="Choose input", command=select_input).pack(anchor="w", padx=16, pady=4)

    tk.Label(root, text="Output file").pack(anchor="w", padx=16, pady=(8, 4))
    tk.Entry(root, textvariable=output_var, width=80).pack(padx=16)
    tk.Button(root, text="Choose output", command=select_output).pack(anchor="w", padx=16, pady=4)

    tk.Button(root, text="Generate report", command=generate, height=2).pack(pady=12)
    root.mainloop()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate formatted Excel reports from CSV or Excel files.")
    parser.add_argument("--input", "-i", help="Path to input CSV/XLSX file")
    parser.add_argument("--output", "-o", help="Path to output XLSX report")
    parser.add_argument("--gui", action="store_true", help="Open simple Tkinter interface")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    try:
        if args.gui:
            run_tkinter()
        else:
            run_cli(args.input, args.output)
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
