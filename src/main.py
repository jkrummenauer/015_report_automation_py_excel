from pathlib import Path

from process_sales import load_sales, indexes_calculator
from genearate_report import generate_excel_report


def main():
    caminho_entrada = Path("data/input/vendas.xlsx")
    caminho_saida = Path("data/output/relatorio_vendas.xlsx")

    if not caminho_entrada.exists():
        raise FileNotFoundError(
            "Arquivo de vendas não encontrado. "
            "Execute primeiro: python src/generate_data_example.py"
        )

    df = load_sales(caminho_entrada)
    indicadores = indexes_calculator(df)

    generate_excel_report(df, indicadores, caminho_saida)


if __name__ == "__main__":
    main()