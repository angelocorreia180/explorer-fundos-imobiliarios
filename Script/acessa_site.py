from selenium import webdriver
from selenium.webdriver.common.by import By
from datetime import datetime
from sqlalchemy import create_engine
from io import StringIO
import pandas as pd
import time
import re

# Configura o navegador
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)

# Acessa o site
driver.get("https://www.fundsexplorer.com.br/ranking")
time.sleep(10)  # Aguarda o carregamento da tabela

# Clica no botão de configuração de colunas
config_button = driver.find_element(By.XPATH, '//*[@id="colunas-ranking__select-button"]')
config_button.click()
time.sleep(1)

# Clica na opção "Selecionar Todos"
select_all_checkbox = driver.find_element(By.XPATH, '//*[@id="colunas-ranking__select"]/li[1]/label')
driver.execute_script("arguments[0].click();", select_all_checkbox)
time.sleep(2)

# Localiza a tabela pelo ID
table = driver.find_element(By.ID, "upTo--default-fiis-table")
html = table.get_attribute("outerHTML")

# Converte para DataFrame
df = pd.read_html(StringIO(html))[0]

# Corrige a coluna "Último Dividendo" manualmente
if "Último Dividendo" in df.columns:
    df["Último Dividendo"] = df["Último Dividendo"].astype(str).str.zfill(3)  # garante 3 dígitos
    df["Último Dividendo"] = df["Último Dividendo"].str.replace(',', '').str.replace('.', '')  # remove separadores errados
    df["Último Dividendo"] = df["Último Dividendo"].apply(lambda x: f"{x[:-2]}.{x[-2:]}" if len(x) > 2 else f"0.{x.zfill(2)}")
    df["Último Dividendo"] = df["Último Dividendo"].astype(float)


def corrigir_preco(valor):
    valor = str(valor).strip()

    # Remove R$, espaços e pontos extras
    valor = re.sub(r'[^\d,]', '', valor)

    # Se tiver vírgula, assume que já está no formato correto
    if ',' in valor:
        partes = valor.split(',')
        if len(partes[-1]) == 2:
            valor = '.'.join([re.sub(r'\D', '', partes[0]), partes[1]])
        else:
            valor = re.sub(r'\D', '', valor)
            valor = valor[:-2] + '.' + valor[-2:]
    else:
        # Se não tiver vírgula, insere ponto antes dos dois últimos dígitos
        valor = re.sub(r'\D', '', valor)
        if len(valor) > 2:
            valor = valor[:-2] + '.' + valor[-2:]
        else:
            valor = '0.' + valor.zfill(2)

    try:
        return float(valor)
    except:
        return None

# Aplica a correção na coluna "Preço Atual (R$)"
if "Preço Atual (R$)" in df.columns:
    df["Preço Atual (R$)"] = df["Preço Atual (R$)"].apply(corrigir_preco)

# Corrige a coluna "Liquidez Diária (R$)"
if "Liquidez Diária (R$)" in df.columns:
    df["Liquidez Diária (R$)"] = (
        df["Liquidez Diária (R$)"]
        .astype(str)
        .str.replace('.', '', regex=False)  # remove pontos
        .str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Patrimônio Líquido"
if "Patrimônio Líquido" in df.columns:
    df["Patrimônio Líquido"] = (
        df["Patrimônio Líquido"]
        .astype(str)
        .str.replace('.', '', regex=False)  # remove pontos
        .str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "VPA"
if "VPA" in df.columns:
    df["VPA"] = (
        df["VPA"]
        .astype(str)
        .str.replace('.', '', regex=False)  # remove pontos
        .str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Volatilidade"
if "Volatilidade" in df.columns:
    df["Volatilidade"] = (
        df["Volatilidade"]
        .astype(str)
        .str.replace('.', '', regex=False)  # remove pontos
        .str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Num. Cotistas"
if "Num. Cotistas" in df.columns:
    df["Num. Cotistas"] = (
        df["Num. Cotistas"]
        .astype(str)
        .str.replace('.', '', regex=False)  # remove pontos
        .str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Dividend Yield"
if "Dividend Yield" in df.columns:
    df["Dividend Yield"] = (
        df["Dividend Yield"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY (3M) Acumulado"
if "DY (3M) Acumulado" in df.columns:
    df["DY (3M) Acumulado"] = (
        df["DY (3M) Acumulado"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY (6M) Acumulado"
if "DY (6M) Acumulado" in df.columns:
    df["DY (6M) Acumulado"] = (
        df["DY (6M) Acumulado"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY (12M) Acumulado"
if "DY (12M) Acumulado" in df.columns:
    df["DY (12M) Acumulado"] = (
        df["DY (12M) Acumulado"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY (3M) média"
if "DY (3M) média" in df.columns:
    df["DY (3M) média"] = (
        df["DY (3M) média"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY (6M) média"
if "DY (6M) média" in df.columns:
    df["DY (6M) média"] = (
        df["DY (6M) média"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY (12M) média"
if "DY (12M) média" in df.columns:
    df["DY (12M) média"] = (
        df["DY (12M) média"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY Ano"
if "DY Ano" in df.columns:
    df["DY Ano"] = (
        df["DY Ano"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Variação Preço"
if "Variação Preço" in df.columns:
    df["Variação Preço"] = (
        df["Variação Preço"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Rentab. Período"
if "Rentab. Período" in df.columns:
    df["Rentab. Período"] = (
        df["Rentab. Período"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Rentab. Acumulada"
if "Rentab. Acumulada" in df.columns:
    df["Rentab. Acumulada"] = (
        df["Rentab. Acumulada"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "DY Patrimonial"
if "DY Patrimonial" in df.columns:
    df["DY Patrimonial"] = (
        df["DY Patrimonial"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Variação Patrimonial"
if "Variação Patrimonial" in df.columns:
    df["Variação Patrimonial"] = (
        df["Variação Patrimonial"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Rentab. Patr. Período"
if "Rentab. Patr. Período" in df.columns:
    df["Rentab. Patr. Período"] = (
        df["Rentab. Patr. Período"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Corrige a coluna "Rentab. Patr. Acumulada"
if "Rentab. Patr. Acumulada" in df.columns:
    df["Rentab. Patr. Acumulada"] = (
        df["Rentab. Patr. Acumulada"]
        .astype(str)
        .str.replace('%', '', regex=False)  # remove o símbolo de porcentagem
        .str.replace('.', '')              # troca vírgula por ponto decimal
	.str.replace(',', '.')              # troca vírgula por ponto decimal
        .str.strip()
        .astype(float)
    )

# Adiciona coluna com data e hora da execução
data_execucao = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
df["Data Execução"] = data_execucao

# Conexão com o PostgreSQL
engine = create_engine('postgresql+psycopg2://postgres:password%40@localhost:5432/postgres')

# Testa a conexão
with engine.connect() as conn:
	print("Conexão com PostgreSQL bem-sucedida!")

# Renomeia colunas para compatibilidade
df.columns = [col.upper().replace(' ', '_') for col in df.columns]

# Insere os dados na tabela
df.to_sql('TB_FUNDS_EXPLORER', engine, if_exists='append', index=False)
print("Dados inseridos com sucesso!")

# Encerra o navegador
driver.quit()