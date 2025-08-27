import pandas as pd
import mysql.connector

# Conectando ao banco de dados MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="ddcovid"
)

# Lendo dados da tabela status_covid
df = pd.read_sql("SELECT * FROM status_covid", conn)

# 1️⃣ Casos de morte por cidade
mortes_por_cidade = df[['city', 'deaths']].sort_values(by='deaths', ascending=False)
print("===== Casos de morte por cidade =====")
print(mortes_por_cidade)

# 2️⃣ População estimada antes e depois dos casos
df['population_after_cases'] = df['estimated_population'] - df['confirmed']
populacao_estimadas = df[['city', 'estimated_population', 'population_after_cases']]
print("\n===== População estimada antes e depois dos casos =====")
print(populacao_estimadas)

# 3️⃣ Maior cidade com quantidade de casos
maior_cidade = df.loc[df['estimated_population'].idxmax(), ['city', 'confirmed', 'estimated_population']]
print("\n===== Maior cidade com quantidade de casos =====")
print(maior_cidade)

# 4️⃣ Menor cidade com quantidade de casos
menor_cidade = df.loc[df['estimated_population'].idxmin(), ['city', 'confirmed', 'estimated_population']]
print("\n===== Menor cidade com quantidade de casos =====")
print(menor_cidade)

# Fechando conexão
conn.close()

