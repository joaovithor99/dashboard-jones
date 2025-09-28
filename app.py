import streamlit as st
from modulos.carregador import carregar_e_preparar_dados
from modulos.kpis import exibir_kpis
from modulos.graficos import plotar_balanco, plotar_despesas

st.set_page_config(page_title="Dashboard RJ", layout="wide")

# --- Carregamento dos Dados ---
dados = carregar_e_preparar_dados("Protótipo_Planilha_RJ_PREENCHIDO.xlsx")

# --- Barra Lateral e Filtros ---
st.sidebar.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", width=200)
st.sidebar.header("Dashboard de Análise RJ")

if dados:
    opcoes_mes = sorted(dados['Quadro de Funcionários']['Mês/Ano Ref.'].dropna().unique())
    mes_selecionado = st.sidebar.selectbox("Selecione o Mês/Ano:", options=opcoes_mes, index=len(opcoes_mes)-1)
    
    # --- Filtragem dos Dados ---
    df_func_filtrado = dados['Quadro de Funcionários'][dados['Quadro de Funcionários']['Mês/Ano Ref.'] == mes_selecionado]
    df_dre_filtrado = dados['DRE'][dados['DRE']['Mês/Ano Ref.'] == mes_selecionado]
    df_pag_filtrado = dados['Controle de Pagamentos'][dados['Controle de Pagamentos']['Mês/Ano Ref.'] == mes_selecionado]
    df_cont_filtrado = dados['Dados Contábeis'][dados['Dados Contábeis']['Mês/Ano Ref.'] == mes_selecionado]

    # --- Corpo Principal do Dashboard ---
    st.title(f"Análise Mensal da Recuperação Judicial - {mes_selecionado}")
    
    exibir_kpis(df_func_filtrado, df_dre_filtrado, df_cont_filtrado)

    st.markdown("<hr>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        plotar_balanco(df_cont_filtrado)
    with col2:
        plotar_despesas(df_pag_filtrado)
    
    st.markdown("<hr>", unsafe_allow_html=True)

    with st.expander("Clique para ver os Detalhes das Tabelas"):
        st.subheader("Tabela de Funcionários")
        st.dataframe(df_func_filtrado)
        st.subheader("Dados Contábeis")
        st.dataframe(df_cont_filtrado)
else:
    st.warning("A planilha de dados não foi encontrada. Execute o script de inserção de dados.")