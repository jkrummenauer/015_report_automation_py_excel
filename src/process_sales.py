import pandas as pd


def load_sales(caminho_arquivo):
    df = pd.read_excel(caminho_arquivo)

    colunas_obrigatorias = [
        "Data",
        "Vendedor",
        "Produto",
        "Regiao",
        "Quantidade",
        "Valor_Unitario",
        "Valor_Total",
    ]

    for coluna in colunas_obrigatorias:
        if coluna not in df.columns:
            raise ValueError(f"Coluna obrigatória ausente: {coluna}")

    df["Data"] = pd.to_datetime(df["Data"])
    df["Mes"] = df["Data"].dt.to_period("M").astype(str)

    return df


def indexes_calculator(df):
    faturamento_total = df["Valor_Total"].sum()
    quantidade_total = df["Quantidade"].sum()
    ticket_medio = faturamento_total / quantidade_total if quantidade_total > 0 else 0

    vendas_por_vendedor = (
        df.groupby("Vendedor")["Valor_Total"]
        .sum()
        .reset_index()
        .sort_values(by="Valor_Total", ascending=False)
    )

    vendas_por_produto = (
        df.groupby("Produto")["Valor_Total"]
        .sum()
        .reset_index()
        .sort_values(by="Valor_Total", ascending=False)
    )

    vendas_por_regiao = (
        df.groupby("Regiao")["Valor_Total"]
        .sum()
        .reset_index()
        .sort_values(by="Valor_Total", ascending=False)
    )

    vendas_por_mes = (
        df.groupby("Mes")["Valor_Total"]
        .sum()
        .reset_index()
        .sort_values(by="Mes")
    )

    indicadores = {
        "faturamento_total": faturamento_total,
        "quantidade_total": quantidade_total,
        "ticket_medio": ticket_medio,
        "vendas_por_vendedor": vendas_por_vendedor,
        "vendas_por_produto": vendas_por_produto,
        "vendas_por_regiao": vendas_por_regiao,
        "vendas_por_mes": vendas_por_mes,
    }

    return indicadores