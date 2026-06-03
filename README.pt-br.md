# Automação de Relatório com Python e Excel

🌐 Idioma: Português | [English](README.md)


Ferramenta em Python para automatizar a leitura de arquivos Excel/CSV, tratamento de dados, criação de indicadores, geração de gráficos e exportação de um relatório final em Excel formatado.

Este projeto foi criado para demonstrar automação de relatórios para clientes que ainda trabalham com planilhas manuais e precisam reduzir retrabalho, erros e tempo operacional.

## Demonstração

### Gráfico de vendas por região

![Sales by Region](docs/images/sales_by_region.png)

### Gráfico de vendas mensais

![Monthly Sales](docs/images/monthly_sales.png)

## Funcionalidades

- Leitura de arquivos `.csv`, `.xlsx` e `.xls`.
- Validação das colunas obrigatórias.
- Cálculo automático de faturamento por pedido.
- Criação de abas separadas por análise.
- Dashboard inicial no Excel.
- Gráficos dentro do arquivo Excel.
- Exportação de imagens dos gráficos em `.png`.
- Execução via terminal com `python main.py`.
- Interface simples opcional com Tkinter.

## Estrutura do projeto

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
```

## Exemplo de entrada

Arquivo: `data/input/sales_sample.csv`

| order_id | order_date | region | salesperson | product | category | quantity | unit_price | status |
|---:|---|---|---|---|---|---:|---:|---|
| 1001 | 2026-01-03 | South | Ana Silva | Notebook Pro | Electronics | 2 | 4200.00 | Paid |
| 1002 | 2026-01-05 | North | Carlos Lima | Office Chair | Furniture | 5 | 650.00 | Paid |
| 1003 | 2026-01-07 | Southeast | Marina Costa | Monitor 27 | Electronics | 3 | 1250.00 | Paid |

## Exemplo de saída

Arquivo gerado: `data/output/sales_report.xlsx`

O relatório final contém as seguintes abas:

| Aba | Descrição |
|---|---|
| Dashboard | Indicadores principais e gráficos |
| Raw Data | Base tratada com coluna de faturamento total |
| Sales by Region | Faturamento agrupado por região |
| Sales by Category | Faturamento agrupado por categoria |
| Monthly Sales | Faturamento agrupado por mês |
| Salesperson Ranking | Ranking de vendedores |

## Instalação

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/python-excel-report-automation.git
cd python-excel-report-automation
```

Crie e ative um ambiente virtual:

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como usar

### Uso básico

```bash
python main.py
```

Esse comando lê o arquivo padrão:

```text
data/input/sales_sample.csv
```

E gera o relatório em:

```text
data/output/sales_report.xlsx
```

### Informando entrada e saída manualmente

```bash
python main.py --input data/input/sales_sample.csv --output data/output/sales_report.xlsx
```

Ou usando aliases:

```bash
python main.py -i data/input/sales_sample.csv -o data/output/sales_report.xlsx
```

### Abrindo a interface Tkinter

```bash
python main.py --gui
```

A interface permite selecionar o arquivo de entrada e o local onde o relatório será salvo.

## Formato esperado da base

A planilha de entrada deve conter as seguintes colunas:

| Coluna | Descrição |
|---|---|
| order_id | Identificador do pedido |
| order_date | Data do pedido |
| region | Região da venda |
| salesperson | Nome do vendedor |
| product | Produto vendido |
| category | Categoria do produto |
| quantity | Quantidade vendida |
| unit_price | Preço unitário |
| status | Status do pedido: Paid, Pending ou Canceled |

## Tecnologias utilizadas

- Python
- Pandas
- OpenPyXL
- Matplotlib
- Tkinter

## Casos de uso para clientes

Este projeto pode ser adaptado para:

- relatórios financeiros;
- relatórios comerciais;
- consolidação de planilhas de vendas;
- dashboards operacionais;
- automação de arquivos recebidos por e-mail;
- relatórios recorrentes para diretoria;
- transformação de CSV em Excel formatado;
- criação de indicadores a partir de bases manuais.

## Melhorias futuras

- Envio automático do relatório por e-mail.
- Integração com banco de dados.
- Agendamento diário/semanal da rotina.
- Upload de arquivos via interface web.
- Geração de relatório em PDF.
- Logs de execução.
- Testes automatizados com pytest.

## Autor

Desenvolvido como projeto de portfólio para demonstração de automação com Python, Excel e análise de dados.
