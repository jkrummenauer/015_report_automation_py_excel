from pathlib import Path
from datetime import datetime, timedelta
import random

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "input" /  "vendas_simuladas.xlsx"


def gerar_datas_ultimos_12_meses(qtd_registros: int) -> list[datetime]:
    hoje = datetime.today()
    data_inicial = hoje - timedelta(days=365)

    datas = []

    for _ in range(qtd_registros):
        dias_aleatorios = random.randint(0, 365)
        data_venda = data_inicial + timedelta(days=dias_aleatorios)
        datas.append(data_venda)

    return datas


def gerar_base_vendas(qtd_registros: int = 200) -> pd.DataFrame:
    random.seed(42)

    vendedores = [
        "Ana Souza",
        "Bruno Lima",
        "Carla Mendes",
        "Daniel Costa",
        "Eduarda Rocha",
        "Felipe Martins",
        "Gabriela Alves",
        "Henrique Dias",
        "Isabela Torres",
        "João Pereira",
        "Laura Ribeiro",
        "Marcelo Freitas",
        "Natália Gomes",
        "Paulo Nunes",
        "Renata Barros",
    ]

    regioes = [
        "Sul",
        "Sudeste",
        "Centro-Oeste",
        "Nordeste",
        "Norte",
    ]

    unidades = [
        "Porto Alegre",
        "Curitiba",
        "São Paulo",
        "Rio de Janeiro",
        "Belo Horizonte",
        "Brasília",
        "Recife",
        "Salvador",
        "Manaus",
    ]

    produtos = [
        "Notebook Corporativo",
        "Monitor 24 Polegadas",
        "Licença de Software",
        "Servidor Compacto",
        "Serviço de Implantação",
        "Suporte Técnico Mensal",
        "Treinamento Corporativo",
    ]

    datas = gerar_datas_ultimos_12_meses(qtd_registros)

    registros = []

    for i in range(qtd_registros):
        produto = random.choice(produtos)
        vendedor = random.choice(vendedores)
        regiao = random.choice(regioes)
        unidade = random.choice(unidades)

        quantidade = random.randint(1, 20)
        preco_unitario = round(random.uniform(150, 8500), 2)
        valor_total = round(quantidade * preco_unitario, 2)

        registros.append(
            {
                "ID Venda": i + 1,
                "Data Venda": datas[i],
                "Ano-Mês": datas[i].strftime("%Y-%m"),
                "Região": regiao,
                "Unidade": unidade,
                "Vendedor": vendedor,
                "Produto": produto,
                "Quantidade": quantidade,
                "Preço Unitário": preco_unitario,
                "Valor Total": valor_total,
            }
        )

    df = pd.DataFrame(registros)
    df = df.sort_values(by="Data Venda").reset_index(drop=True)

    return df


def salvar_base_vendas() -> None:

    df = gerar_base_vendas()

    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Base de Vendas")

    print(f"Base simulada criada com sucesso em: {OUTPUT_FILE}")


if __name__ == "__main__":
    salvar_base_vendas()