import sqlite3
import os
import pandas as pd

# Definir o nome do banco de dados
nome_banco = 'energia.db'

# Definir os arquivos SQL

base_dir = os.path.dirname(os.path.abspath(__file__))
tabelas = os.path.join(base_dir, '002 - Tabelas.sql')
dados = os.path.join(base_dir, '003 - Dados.sql')

# Remove o banco antigo se existir
if os.path.exists(nome_banco):
    os.remove(nome_banco)
    print(f"Banco antigo '{nome_banco}' removido.")

conn = sqlite3.connect(nome_banco) # Conectar (ou criar) o banco de dados
cursor = conn.cursor() # cursor para executar comandos SQL

print(f"Banco '{nome_banco}' criado/conectado com sucesso!")

def executar_arquivo_sql(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            script_sql = f.read()
            cursor.executescript(script_sql) # executa o script SQL
        print(f"Arquivo '{nome_arquivo}' executado com sucesso.")
    except FileNotFoundError:
        print(f"ERRO: O arquivo '{nome_arquivo}' não foi encontrado na pasta.")
    except Exception as e:
        print(f"ERRO ao executar '{nome_arquivo}': {e}")


executar_arquivo_sql(tabelas)
executar_arquivo_sql(dados)

conn.commit() # salva as alterações 
conn.close() # fecha a conexão

print("Setup concluído.")