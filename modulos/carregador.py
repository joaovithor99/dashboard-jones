import pandas as pd
import streamlit as st

@st.cache_data
def carregar_e_preparar_dados(caminho_arquivo):
    """Carrega dados de todas as abas de uma planilha Excel e padroniza as colunas de data."""
    try:
        dados_completos = pd.read_excel(caminho_arquivo, sheet_name=None)
        
        for nome_aba, df in dados_completos.items():
            if 'Mês/Ano Ref.' in df.columns:
                df['Mês/Ano Ref.'] = df['Mês/Ano Ref.'].astype(str)
        
        return dados_completos
    except Exception as e:
        st.error(f"Erro ao carregar o arquivo Excel: {e}")
        return None