import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(page_title="Dashboard RJ", layout="wide")

@st.cache_data
def carregar_dados(caminho_arquivo):
    try:
        return pd.read_excel(caminho_arquivo, sheet_name=None)
    except Exception as e:
        st.error(f"Erro ao carregar o arquivo Excel: {e}")
        return None

dados = carregar_dados("Protótipo_Planilha_RJ_PREENCHIDO.xlsx")

st.sidebar.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", width=200)
st.sidebar.header("Dashboard de Análise RJ")

if dados:
    for nome_aba, df in dados.items():
        if 'Mês/Ano Ref.' in df.columns:
            df['Mês/Ano Ref.'] = df['Mês/Ano Ref.'].astype(str)

    df_funcionarios = dados['Quadro de Funcionários']
    opcoes_mes = sorted(df_funcionarios['Mês/Ano Ref.'].dropna().unique())
    
    mes_ano_ref = st.sidebar.selectbox("Selecione o Mês/Ano:", options=opcoes_mes, index=len(opcoes_mes)-1)
    
    # --- FILTRANDO TODOS OS DATAFRAMES ---
    df_funcionarios_filtrado = df_funcionarios[df_funcionarios['Mês/Ano Ref.'] == mes_ano_ref]
    df_dre_filtrado = dados['DRE'][dados['DRE']['Mês/Ano Ref.'] == mes_ano_ref]
    df_pagamentos_filtrado = dados['Controle de Pagamentos'][dados['Controle de Pagamentos']['Mês/Ano Ref.'] == mes_ano_ref]
    df_contabil_filtrado = dados['Dados Contábeis'][dados['Dados Contábeis']['Mês/Ano Ref.'] == mes_ano_ref]

    st.title(f"Análise Mensal da Recuperação Judicial - {mes_ano_ref}")

    # --- CÁLCULO DOS KPIs ---
    total_funcionarios = df_funcionarios_filtrado.shape[0]
    custo_folha = df_funcionarios_filtrado['Salário + Encargos'].sum()
    lucro_prejuizo = df_dre_filtrado['Lucro/Prejuízo'].iloc[0] if not df_dre_filtrado.empty else 0
    total_pago = df_pagamentos_filtrado['Valor'].sum()
    total_ativos = df_contabil_filtrado[df_contabil_filtrado['Tipo (Ativo/Passivo)'] == 'Ativo']['Valor'].sum()
    total_passivos = df_contabil_filtrado[df_contabil_filtrado['Tipo (Ativo/Passivo)'] == 'Passivo']['Valor'].sum()
    patrimonio_liquido = total_ativos - total_passivos

    # --- EXIBIÇÃO DOS KPIs ---
    st.subheader("Resumo Gerencial do Mês")
    cols_kpi = st.columns(5)
    cols_kpi[0].metric("Nº de Funcionários", f"{total_funcionarios}")
    cols_kpi[1].metric("Custo da Folha", f"R$ {custo_folha:,.2f}")
    cols_kpi[2].metric("Lucro/Prejuízo", f"R$ {lucro_prejuizo:,.2f}")
    cols_kpi[3].metric("Total de Ativos", f"R$ {total_ativos:,.2f}")
    cols_kpi[4].metric("Patrimônio Líquido", f"R$ {patrimonio_liquido:,.2f}", delta=f"{patrimonio_liquido - total_passivos:,.2f} vs Passivos")

    st.markdown("<hr>", unsafe_allow_html=True)

    # --- GRÁFICOS EM COLUNAS ---
    col_graf1, col_graf2 = st.columns(2)
    
    with col_graf1:
        st.subheader("Balanço: Ativos vs Passivos")
        if not df_contabil_filtrado.empty:
            fig = px.bar(df_contabil_filtrado, x='Tipo (Ativo/Passivo)', y='Valor', color='Conta/Descrição',
                         title='Composição de Ativos e Passivos', text_auto='.2s',
                         color_discrete_sequence=px.colors.qualitative.Pastel)
            fig.update_layout(barmode='stack', yaxis_title='Valor (R$)')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Não há dados contábeis para o período.")
    
    with col_graf2:
        st.subheader("Despesas do Mês")
        if not df_pagamentos_filtrado.empty:
            pagamentos_por_tipo = df_pagamentos_filtrado.groupby('Tipo Despesa')['Valor'].sum().sort_values(ascending=False)
            fig = px.pie(pagamentos_por_tipo, values='Valor', names=pagamentos_por_tipo.index, 
                         title='Distribuição de Pagamentos por Tipo', hole=.3,
                         color_discrete_sequence=px.colors.sequential.RdBu)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Não há dados de pagamento para o período.")

    st.markdown("<hr>", unsafe_allow_html=True)

    # --- TABELAS DETALHADAS COM EXPANDER ---
    with st.expander("Clique para ver a Tabela de Funcionários Detalhada"):
        st.dataframe(df_funcionarios_filtrado)
    with st.expander("Clique para ver a Tabela de Dados Contábeis"):
        st.dataframe(df_contabil_filtrado)

else:
    st.warning("A planilha não pôde ser carregada. Verifique o nome e o caminho do arquivo.")