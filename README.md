# Python Excel Report Automation

Ferramenta em Python para automatizar a leitura de arquivos Excel/CSV, 
tratamento de dados, criação de indicadores, geração de gráficos e 
exportação de um relatório final em Excel formatado.

Este projeto foi criado apenas para demonstrar automação de relatório para 
clientes que ainda trabalham com planilhas manuais e precisam reduzir 
retrabalho, erros e tempo operacional.

## Demonstração

### Gráfico de vendas por região

![Sales by Region](docs/images/sales_by_region.png)

### Gráfico de vendas mensais

![Monthly Sales](docs/images/monthly_sales.png)

## Funcionalidades

- Leitura de arquivos `.csv`, `.xlsx` e `.xls`.
- Validação das colunas obrigatórias.
- Cálculo automático de
  - vendas por vendedor;
  - vendas por produto;
  - vendas por região;
  - vendas por mês, entre outros
- Criação de relatório gerencial agrupado
- Dashboard inicial no Excel.
- Gráficos dentro do arquivo Excel.
- Exportação de imagens dos gráficos em `.png`.
- Execução via terminal com `python main.py`.

## Opções de Evolução
- Interface opcional com Tkinter;
- Envio automático por e-mail;
- Rotina de geração automática sem interação humana (diário/semanal/customizável);
- Aprovação de envio por whatsapp ou por telegram;
- Upload de arquivos via interface web;
- Geração de relatório em pdf;
- Logs de execução;
- Testes automatizados com pytest.

## Casos de uso para clientes

Projeto customizável, pode evoluir para:

- relatórios financeiros;
- relatórios comerciais;
- consolidação de planilhas de vendas;
- dashboards operacionais;
- automação de arquivos recebidos por e-mail;
- relatórios recorrentes para diretoria;
- transformação de CSV em Excel formatado;
- criação de indicadores a partir de bases manuais.

## Estrutura do projeto

```text
python-excel-report-automation/
├── data/
│   ├── input/
│   │   ├── sales_sample.csv
│   │   └── vendas.xlsx
│   └── output/
│       └── relatorio_vendas.xlsx
├── docs/
│   └── images/
│       ├── monthly_sales.png
│       └── sales_by_region.png
├── src/
│   ├── gererate_reoport.py
│   ├── generate_data_example.py
│   ├── main.py
│   └── process_sales.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Exemplo de entrada

Arquivo: `data/input/vendas.xlsx`

|       Data | Vendedor | Produto  | Regiao  | Quantidade | Valor_Unit | Valor_Total |
|-----------:|----------|----------|---------|------------|------------|-------------|
| 2026-01-05 | Ana      | Notebook | Sul     | 2          | 3500.00    | 7000.00     |
| 2026-01-10 | Bruno    | Mouse    | Sudeste | 10         | 80.00      | 800.00      |
| 2026-01-15 | Carlos   | Monitor  | Sul     | 3          | 1200.00    | 3600        |

## Exemplo de saída

Arquivo gerado: `data/output/relatorio_vendas.xlsx`

O relatório final contém as seguintes abas:

| Aba                 | Descrição                                    |
|---------------------|----------------------------------------------|
| Report              | Indicadores principais e gráficos            |
| Vendas por Vendedor | Faturamento agrupado por região              |
| Vendas por Produto  | Faturamento agrupado por categoria           |
| Vendas por Região   | Faturamento agrupado por mês                 |
| Vendas por Mês      | Ranking de vendedores                        |
| Base de Vendas      | Base tratada com coluna de faturamento total |

## Instalação

Clone o repositório:

```bash
git clone https://github.com/jkrummenauer/python-excel-report-automation.git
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
data/input/vendas.xlsx
```

E gera o relatório em:

```text
data/output/relatorio_vendas.xlsx
```

### Informando entrada e saída manualmente

```bash
python main.py --input data/input/vendas.xlsx --output data/output/relatorio_vendas.xlsx
```

Ou usando aliases:

```bash
python main.py -i data/input/vendas.xlsx -o data/output/relatorio_vendas.xlsx
```

## Formato esperado da base

A planilha de entrada deve conter as seguintes colunas:

| Coluna         | Descrição                                   |
|----------------|---------------------------------------------|
| Data           | Data do pedido                              |
| Vendedor       | Nome do vendedor                            |
| Produto        | Nome do produto                             |
| Região         | Região da venda                             |
| Quantidade     | Quantidade vendida                          |
| Valor_Unitário | Valor da unidade do produto                 |
| Valor_Total    | Quantidade vendida                          |

## Tecnologias utilizadas

- Python
- Pandas
- OpenPyXL
- Matplotlib

## Autor

Desenvolvido como projeto de portfólio para demonstração de automação 
com Python, Excel e análise de dados.
