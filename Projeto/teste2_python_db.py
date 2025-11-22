import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
# Configuração
DB_NAME = 'energia.db'

def generate_chart():
    """Gera o gráfico solicitado no Teste 2."""
    conn = sqlite3.connect(DB_NAME)
    
    query = """
    SELECT 
        r.data_registro,
        g.nome_gerador,
        r.geracao_energia_kWh
    FROM tb_registro_geracao r
    JOIN tb_gerador g ON r.id_gerador = g.id_gerador
    ORDER BY r.data_registro
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        print("Nenhum dado encontrado para gerar o gráfico.")
        return

    # Converter data para datetime
    df['data_registro'] = pd.to_datetime(df['data_registro'])
    
    # Pivotar para ter geradores como colunas
    df_pivot = df.pivot(index='data_registro', columns='nome_gerador', values='geracao_energia_kWh')
    
    # Plotar
    plt.figure(figsize=(12, 6))
    df_pivot.plot(kind='line', ax=plt.gca())
    
    plt.title('Geração de Energia por Dia e Gerador')
    plt.xlabel('Data')
    plt.ylabel('Geração (kWh)')
    plt.legend(title='Gerador')
    plt.grid(True)
    plt.tight_layout()
    
    plt.show() 

if __name__ == "__main__":
    generate_chart() 
