# Python Excel Report Automation

🌐 Language: [Português](README.pt-BR.md) | English

Python tool for automating the reading of Excel/CSV files, data processing, indicator creation, chart generation, and export of a final formatted Excel report.

This project was created to demonstrate report automation for clients who still work with manual spreadsheets and need to reduce rework, errors, and operational time.

## Demo

### Sales by Region Chart

![Sales by Region](docs/images/sales_by_region.png)

### Monthly Sales Chart

![Monthly Sales](docs/images/monthly_sales.png)

## Features

- Reading `.csv`, `.xlsx`, and `.xls` files.
- Validation of required columns.
- Automatic calculation of revenue per order.
- Creation of separate sheets by analysis.
- Initial dashboard in Excel.
- Charts inside the Excel file.
- Export of chart images in `.png`.
- Execution via terminal with `python main.py`.
- Optional simple interface with Tkinter.

## Project Structure

```text
python-excel-report-automation/
├── data/
│   ├── input/
│   │   └── sales_sample.csv
│   └── output/
│       ├── sales_report.xlsx
│       ├── sales_by_region.png
│       └── monthly_sales.png
├── docs/
│   └── images/
│       ├── sales_by_region.png
│       └── monthly_sales.png
├── main.py
├── requirements.txt
├── .gitignore
└── README.md