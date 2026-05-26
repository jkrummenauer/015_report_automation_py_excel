
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


def columns_width_adjustment(ws):
    for coluna in ws.columns:
        maior_tamanho = 0
        letra_coluna = get_column_letter(coluna[0].column)

        for celula in coluna:
            if celula.value is not None:
                maior_tamanho = max(maior_tamanho, len(str(celula.value)))

        ws.column_dimensions[letra_coluna].width = maior_tamanho + 3


def aplicar_borda_intervalo(ws, min_row, max_row, min_col, max_col):
    borda_fina = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    for linha in ws.iter_rows(
        min_row=min_row,
        max_row=max_row,
        min_col=min_col,
        max_col=max_col,
    ):
        for celula in linha:
            celula.border = borda_fina
            celula.alignment = Alignment(vertical="center")


def aplicar_cabecalho_intervalo(ws, row, min_col, max_col):
    preenchimento_cabecalho = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid",
    )

    fonte_cabecalho = Font(
        color="FFFFFF",
        bold=True,
    )

    for linha in ws.iter_rows(
        min_row=row,
        max_row=row,
        min_col=min_col,
        max_col=max_col,
    ):
        for celula in linha:
            celula.fill = preenchimento_cabecalho
            celula.font = fonte_cabecalho
            celula.alignment = Alignment(horizontal="center", vertical="center")


def sheet_formating(ws):
    """
    Formatação geral para a aba Base de Vendas.
    Considera que a tabela começa em B2.
    """
    aplicar_cabecalho_intervalo(
        ws=ws,
        row=2,
        min_col=2,
        max_col=ws.max_column,
    )

    aplicar_borda_intervalo(
        ws=ws,
        min_row=2,
        max_row=ws.max_row,
        min_col=2,
        max_col=ws.max_column,
    )

    columns_width_adjustment(ws)

def criar_bloco_tabela(
    ws,
    titulo,
    dataframe,
    linha_inicial,
    coluna_inicial=2,
    tipo_grafico="bar",
):
    """
    Cria um bloco de relatório na aba Report e adiciona um gráfico ao lado.

    coluna_inicial=2 significa coluna B.
    O gráfico será colocado algumas colunas à direita da tabela.
    """

    # Título do bloco
    ws.cell(row=linha_inicial, column=coluna_inicial).value = titulo
    ws.cell(row=linha_inicial, column=coluna_inicial).font = Font(
        size=14,
        bold=True,
        color="1F4E78",
    )

    # Cabeçalho da tabela
    linha_cabecalho = linha_inicial + 2

    for indice_coluna, nome_coluna in enumerate(dataframe.columns, start=coluna_inicial):
        ws.cell(row=linha_cabecalho, column=indice_coluna).value = nome_coluna

    # Dados da tabela
    linha_dados = linha_cabecalho + 2

    for _, row in dataframe.iterrows():
        for indice_coluna, valor in enumerate(row, start=coluna_inicial):
            ws.cell(row=linha_dados, column=indice_coluna).value = valor
        linha_dados += 1

    max_row = linha_dados - 1
    max_col = coluna_inicial + len(dataframe.columns) - 1

    aplicar_cabecalho_intervalo(
        ws=ws,
        row=linha_cabecalho,
        min_col=coluna_inicial,
        max_col=max_col,
    )

    aplicar_borda_intervalo(
        ws=ws,
        min_row=linha_cabecalho,
        max_row=max_row,
        min_col=coluna_inicial,
        max_col=max_col,
    )

    # Criação do gráfico
    if tipo_grafico == "line":
        grafico = LineChart()
    else:
        grafico = BarChart()

    grafico.title = titulo
    grafico.y_axis.title = "Valor Total"
    grafico.x_axis.title = dataframe.columns[0]

    dados = Reference(
        ws,
        min_col=coluna_inicial + 1,
        min_row=linha_cabecalho,
        max_row=max_row,
    )

    categorias = Reference(
        ws,
        min_col=coluna_inicial,
        min_row=linha_cabecalho + 1,
        max_row=max_row,
    )

    grafico.add_data(dados, titles_from_data=True)
    grafico.set_categories(categorias)

    grafico.height = 7
    grafico.width = 14

    coluna_grafico = max_col + 2
    letra_coluna_grafico = get_column_letter(coluna_grafico)
    posicao_grafico = f"{letra_coluna_grafico}{linha_inicial}"

    ws.add_chart(grafico, posicao_grafico)

    # Retorna a próxima linha disponível
    return linha_dados + 8

def summary_sheet(wb, indicadores):
    ws = wb.create_sheet("Report", 0)

    ws["B2"] = "Relatório de Vendas"
    ws["B2"].font = Font(size=18, bold=True, color="1F4E78")

    ws["B3"] = "Indicador"
    ws["C3"] = "Valor"

    dados_resumo = [
        ("Faturamento Total", indicadores["faturamento_total"]),
        ("Quantidade Total Vendida", indicadores["quantidade_total"]),
        ("Ticket Médio", indicadores["ticket_medio"]),
    ]

    linha = 4
    for indicador, valor in dados_resumo:
        ws[f"B{linha}"] = indicador
        ws[f"C{linha}"] = valor
        linha += 1

    ws["C4"].number_format = 'R$ #,##0.00'
    ws["C6"].number_format = 'R$ #,##0.00'

    aplicar_cabecalho_intervalo(
        ws=ws,
        row=3,
        min_col=2,
        max_col=3,
    )

    aplicar_borda_intervalo(
        ws=ws,
        min_row=3,
        max_row=6,
        min_col=2,
        max_col=3,
    )

    proxima_linha = 9

    proxima_linha = criar_bloco_tabela(
        ws=ws,
        titulo="Vendas por Vendedor",
        dataframe=indicadores["vendas_por_vendedor"],
        linha_inicial=proxima_linha,
        coluna_inicial=2,
        tipo_grafico="bar",
    )

    proxima_linha = criar_bloco_tabela(
        ws=ws,
        titulo="Vendas por Produto",
        dataframe=indicadores["vendas_por_produto"],
        linha_inicial=proxima_linha,
        coluna_inicial=2,
        tipo_grafico="bar",
    )

    proxima_linha = criar_bloco_tabela(
        ws=ws,
        titulo="Vendas por Região",
        dataframe=indicadores["vendas_por_regiao"],
        linha_inicial=proxima_linha,
        coluna_inicial=2,
        tipo_grafico="bar",
    )

    criar_bloco_tabela(
        ws=ws,
        titulo="Vendas por Mês",
        dataframe=indicadores["vendas_por_mes"],
        linha_inicial=proxima_linha,
        coluna_inicial=2,
        tipo_grafico="line",
    )

    columns_width_adjustment(ws)


def generate_excel_report(df, indicadores, caminho_saida):
    Path(caminho_saida).parent.mkdir(exist_ok=True)

    with pd.ExcelWriter(caminho_saida, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            sheet_name="Base de Vendas",
            index=False,
            startrow=1,
            startcol=1,
        )

    wb = load_workbook(caminho_saida)

    summary_sheet(wb, indicadores)

    sheet_formating(wb["Base de Vendas"])

    wb.save(caminho_saida)

    print(f"Relatório gerado com sucesso: {caminho_saida}")
