import streamlit as st
import plotly.express as px

def plotar_balanco(df):
    """Plota o gráfico de barras empilhadas de Ativos vs. Passivos."""
    st.subheader("Balanço: Ativos vs Passivos")
    if not df.empty:
        fig = px.bar(df, x='Tipo (Ativo/Passivo)', y='Valor', color='Conta/Descrição',
                     title='Composição de Ativos e Passivos', text_auto='.2s',
                     color_discrete_sequence=px.colors.qualitative.Pastel)
        fig.update_layout(barmode='stack', yaxis_title='Valor (R$)', xaxis_title=None)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Não há dados contábeis para o período.")

def plotar_despesas(df):
    """Plota o gráfico de pizza (donut) das despesas do mês."""
    st.subheader("Despesas do Mês")
    if not df.empty:
        pagamentos_por_tipo = df.groupby('Tipo Despesa')['Valor'].sum().sort_values(ascending=False)
        fig = px.pie(pagamentos_por_tipo, values='Valor', names=pagamentos_por_tipo.index, 
                     title='Distribuição de Pagamentos por Tipo', hole=.3,
                     color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Não há dados de pagamento para o período.")