import streamlit as st

def formatar_moeda_brl(valor):
    """Formata um número para o padrão monetário brasileiro (R$ 1.234,56) sem depender do locale."""
    # Primeiro, formata no padrão americano, que usa ',' para milhar e '.' para decimal
    formatado_us = f'R$ {valor:,.2f}'
    
    # Agora, fazemos um truque para inverter:
    # 1. Troca a vírgula por um caractere temporário ('X')
    # 2. Troca o ponto pela vírgula
    # 3. Troca o caractere temporário ('X') pelo ponto
    formatado_br = formatado_us.replace(',', 'X').replace('.', ',').replace('X', '.')
    
    return formatado_br

def exibir_kpis(df_funcionarios, df_dre, df_contabil):
    """Calcula e exibe os principais KPIs do mês em colunas."""
    st.subheader("Resumo Gerencial do Mês")
    
    total_funcionarios = df_funcionarios.shape[0]
    custo_folha = df_funcionarios['Salário + Encargos'].sum()
    lucro_prejuizo = df_dre['Lucro/Prejuízo'].iloc[0] if not df_dre.empty else 0
    
    total_ativos = df_contabil[df_contabil['Tipo (Ativo/Passivo)'] == 'Ativo']['Valor'].sum()
    total_passivos = df_contabil[df_contabil['Tipo (Ativo/Passivo)'] == 'Passivo']['Valor'].sum()
    patrimonio_liquido = total_ativos - total_passivos

    cols_kpi = st.columns(5)
    
    cols_kpi[0].metric("Nº de Funcionários", f"{total_funcionarios}")
    cols_kpi[1].metric("Custo da Folha", formatar_moeda_brl(custo_folha))
    cols_kpi[2].metric("Lucro/Prejuízo", formatar_moeda_brl(lucro_prejuizo))
    cols_kpi[3].metric("Total de Ativos", formatar_moeda_brl(total_ativos))
    cols_kpi[4].metric("Patrimônio Líquido", formatar_moeda_brl(patrimonio_liquido), 
                       help=f"Ativos ({formatar_moeda_brl(total_ativos)}) - Passivos ({formatar_moeda_brl(total_passivos)})")