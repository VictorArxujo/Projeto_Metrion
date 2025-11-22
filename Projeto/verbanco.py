import sqlite3
import pandas as pd

# Conecta no banco
conn = sqlite3.connect('energia.db')
cursor = conn.cursor()

# 1. Pega o nome de todas as tabelas
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tabelas = cursor.fetchall()

print(f"--- FORAM ENCONTRADAS {len(tabelas)} TABELAS ---")

# 2. Para cada tabela, mostra os dados
for tabela in tabelas:
    nome_tabela = tabela[0]
    print(f"\nAPP: Tabela '{nome_tabela}'")
    print("-" * 30)
    
    # Usa o pandas para deixar a visualização bonita
    try:
        df = pd.read_sql_query(f"SELECT * FROM {nome_tabela} LIMIT 5", conn)
        print(df)
    except Exception as e:
        print(f"Erro ao ler tabela: {e}")
    print("=" * 50)

conn.close()