import pandas as pd
from pathlib import Path


def generate_data_example():
    data = {
        "Data": [
            "2026-01-05", "2026-01-10", "2026-01-15",
            "2026-02-03", "2026-02-12", "2026-02-20",
            "2026-03-01", "2026-03-11", "2026-03-18",
            "2026-04-02", "2026-04-09", "2026-04-25",
        ],
        "Vendedor": [
            "Ana", "Bruno", "Carlos",
            "Ana", "Bruno", "Carlos",
            "Ana", "Bruno", "Carlos",
            "Ana", "Bruno", "Carlos",
        ],
        "Produto": [
            "Notebook", "Mouse", "Monitor",
            "Teclado", "Notebook", "Mouse",
            "Monitor", "Teclado", "Notebook",
            "Mouse", "Monitor", "Teclado",
        ],
        "Regiao": [
            "Sul", "Sudeste", "Sul",
            "Nordeste", "Sudeste", "Sul",
            "Sudeste", "Nordeste", "Sul",
            "Sul", "Sudeste", "Nordeste",
        ],
        "Quantidade": [2, 10, 3, 7, 1, 15, 4, 9, 2, 20, 5, 8],
        "Valor_Unitario": [3500, 80, 1200, 250, 3500, 80, 1200, 250, 3500, 80, 1200, 250],
    }

    df = pd.DataFrame(data)
    df["Data"] = pd.to_datetime(df["Data"])
    df["Valor_Total"] = df["Quantidade"] * df["Valor_Unitario"]

    pasta_data = Path("../data/input")
    pasta_data.mkdir(exist_ok=True)

    caminho_arquivo = pasta_data / "vendas.xlsx"
    df.to_excel(caminho_arquivo, index=False)

    print(f"Arquivo criado com sucesso: {caminho_arquivo}")


if __name__ == "__main__":
    generate_data_example()