from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "input"/ "vendas_simuladas.xlsx"
OUTPUT_FILE = BASE_DIR / "data" / "output" / "relatorio_vendas.xlsx"



def ajustar_largura_colunas(ws) -> None:
    for coluna in ws.columns:
        maior_tamanho = 0
        letra_coluna = get_column_letter(coluna[0].column)

        for celula in coluna:
            if celula.value is not None:
                maior_tamanho = max(maior_tamanho, len(str(celula.value)))

        ws.column_dimensions[letra_coluna].width = maior_tamanho + 3


def aplicar_estilo_tabela(ws, linha_inicial: int, linha_final: int, coluna_inicial: int, coluna_final: int) -> None:
    cor_cabecalho = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid",
    )

    fonte_cabecalho = Font(
        color="FFFFFF",
        bold=True,
    )

    borda = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    for row in ws.iter_rows(
        min_row=linha_inicial,
        max_row=linha_final,
        min_col=coluna_inicial,
        max_col=coluna_final,
    ):
        for cell in row:
            cell.border = borda
            cell.alignment = Alignment(horizontal="center", vertical="center")

            if cell.row == linha_inicial:
                cell.fill = cor_cabecalho
                cell.font = fonte_cabecalho


def aplicar_estilo_base(ws) -> None:
    ws.freeze_panes = "A2"

    aplicar_estilo_tabela(
        ws=ws,
        linha_inicial=1,
        linha_final=ws.max_row,
        coluna_inicial=1,
        coluna_final=ws.max_column,
    )

    for cell in ws["A"]:
        if cell.row > 1:
            cell.number_format = "0"

    for cell in ws["B"]:
        if cell.row > 1:
            cell.number_format = "dd/mm/yyyy"

    for cell in ws["I"]:
        if cell.row > 1:
            cell.number_format = 'R$ #,##0.00'

    for cell in ws["J"]:
        if cell.row > 1:
            cell.number_format = 'R$ #,##0.00'

    ajustar_largura_colunas(ws)


def escrever_dataframe(ws, df: pd.DataFrame, linha: int, coluna: int) -> tuple[int, int]:
    for col_index, nome_coluna in enumerate(df.columns, start=coluna):
        ws.cell(row=linha, column=col_index, value=nome_coluna)

    for row_index, row in enumerate(df.itertuples(index=False), start=linha + 1):
        for col_index, value in enumerate(row, start=coluna):
            ws.cell(row=row_index, column=col_index, value=value)

    linha_final = linha + len(df)
    coluna_final = coluna + len(df.columns) - 1

    aplicar_estilo_tabela(ws, linha, linha_final, coluna, coluna_final)

    for row in ws.iter_rows(
        min_row=linha + 1,
        max_row=linha_final,
        min_col=coluna,
        max_col=coluna_final,
    ):
        for cell in row:
            if isinstance(cell.value, (int, float)):
                cell.number_format = 'R$ #,##0.00'

    return linha_final, coluna_final


def criar_grafico_barras(ws, titulo: str, min_row: int, max_row: int, min_col: int, max_col: int, posicao: str) -> None:
    chart = BarChart()
    chart.title = titulo
    chart.y_axis.title = "Valor Total"
    chart.x_axis.title = "Categoria"

    data = Reference(
        ws,
        min_col=max_col,
        min_row=min_row,
        max_row=max_row,
    )

    categories = Reference(
        ws,
        min_col=min_col,
        min_row=min_row + 1,
        max_row=max_row,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    chart.height = 7
    chart.width = 14

    ws.add_chart(chart, posicao)


def criar_grafico_linha(ws, titulo: str, min_row: int, max_row: int, min_col: int, max_col: int, posicao: str) -> None:
    chart = LineChart()
    chart.title = titulo
    chart.y_axis.title = "Valor Total"
    chart.x_axis.title = "Período"

    data = Reference(
        ws,
        min_col=max_col,
        min_row=min_row,
        max_row=max_row,
    )

    categories = Reference(
        ws,
        min_col=min_col,
        min_row=min_row + 1,
        max_row=max_row,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    chart.height = 7
    chart.width = 14

    ws.add_chart(chart, posicao)


def create_summary(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    sales_by_region = (
        df.groupby("Região", as_index=False)["Valor Total"]
        .sum()
        .sort_values(by="Valor Total", ascending=False)
    )

    sales_by_seller = (
        df.groupby("Vendedor", as_index=False)["Valor Total"]
        .sum()
        .sort_values(by="Valor Total", ascending=False)
    )

    sales_by_period = (
        df.groupby("Ano-Mês", as_index=False)["Valor Total"]
        .sum()
        .sort_values(by="Ano-Mês")
    )

    return sales_by_region, sales_by_seller, sales_by_period


def create_report() -> None:
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "Arquivo de dados não encontrado. Execute primeiro o arquivo generate_sales_data.py"
        )

    df = pd.read_excel(DATA_FILE)

    vendas_por_regiao, vendas_por_vendedor, vendas_por_periodo = create_summary(df)

    total_vendas = df["Valor Total"].sum()
    quantidade_vendida = df["Quantidade"].sum()
    ticket_medio = total_vendas / len(df)
    total_registros = len(df)

    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Base de Dados")

        workbook = writer.book
        relatorio_ws = workbook.create_sheet("Relatório")

        relatorio_ws["A1"] = "Relatório de Vendas - Últimos 12 Meses"
        relatorio_ws["A1"].font = Font(size=18, bold=True, color="1F4E78")

        relatorio_ws["A3"] = "Indicador"
        relatorio_ws["B3"] = "Valor"

        indicadores = [
            ("Total de Vendas", total_vendas),
            ("Quantidade Vendida", quantidade_vendida),
            ("Ticket Médio", ticket_medio),
            ("Total de Registros", total_registros),
            ("Total de Vendedores", df["Vendedor"].nunique()),
            ("Total de Unidades", df["Unidade"].nunique()),
        ]

        for index, indicador in enumerate(indicadores, start=4):
            relatorio_ws.cell(row=index, column=1, value=indicador[0])
            relatorio_ws.cell(row=index, column=2, value=indicador[1])

        aplicar_estilo_tabela(
            ws=relatorio_ws,
            linha_inicial=3,
            linha_final=3 + len(indicadores),
            coluna_inicial=1,
            coluna_final=2,
        )

        for row in range(4, 10):
            relatorio_ws.cell(row=row, column=2).number_format = 'R$ #,##0.00'

        relatorio_ws["A12"] = "Vendas por Região"
        relatorio_ws["A12"].font = Font(size=14, bold=True)

        linha_final_regiao, coluna_final_regiao = escrever_dataframe(
            ws=relatorio_ws,
            df=vendas_por_regiao,
            linha=13,
            coluna=1,
        )

        relatorio_ws["D12"] = "Vendas por Vendedor"
        relatorio_ws["D12"].font = Font(size=14, bold=True)

        linha_final_vendedor, coluna_final_vendedor = escrever_dataframe(
            ws=relatorio_ws,
            df=vendas_por_vendedor,
            linha=13,
            coluna=4,
        )

        relatorio_ws["G12"] = "Vendas por Período"
        relatorio_ws["G12"].font = Font(size=14, bold=True)

        linha_final_periodo, coluna_final_periodo = escrever_dataframe(
            ws=relatorio_ws,
            df=vendas_por_periodo,
            linha=13,
            coluna=7,
        )

    wb = load_workbook(OUTPUT_FILE)

    ws_base = wb["Base de Dados"]
    ws_relatorio = wb["Relatório"]

    aplicar_estilo_base(ws_base)

    criar_grafico_barras(
        ws=ws_relatorio,
        titulo="Vendas por Região",
        min_row=13,
        max_row=linha_final_regiao,
        min_col=1,
        max_col=2,
        posicao="A33",
    )

    criar_grafico_barras(
        ws=ws_relatorio,
        titulo="Vendas por Vendedor",
        min_row=13,
        max_row=linha_final_vendedor,
        min_col=4,
        max_col=5,
        posicao="I33",
    )

    criar_grafico_linha(
        ws=ws_relatorio,
        titulo="Vendas por Período",
        min_row=13,
        max_row=linha_final_periodo,
        min_col=7,
        max_col=8,
        posicao="A50",
    )

    ajustar_largura_colunas(ws_relatorio)

    ws_relatorio.freeze_panes = "A3"

    wb.save(OUTPUT_FILE)

    print(f"Relatório criado com sucesso em: {OUTPUT_FILE}")


if __name__ == "__main__":
    create_report()




