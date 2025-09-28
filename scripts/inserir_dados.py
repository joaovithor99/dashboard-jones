import pandas as pd

nome_arquivo_saida = "Protótipo_Planilha_RJ_PREENCHIDO.xlsx"

# --- DADOS JÁ EXISTENTES (Funcionários, DRE, Pagamentos) ---
df_funcionarios = pd.DataFrame({
    'ID Funcionário': [1, 2, 3, 1, 2, 4], 'Mês/Ano Ref.': ['09/2025', '09/2025', '09/2025', '10/2025', '10/2025', '10/2025'],
    'Nome': ['João Silva', 'Maria Oliveira', 'Carlos Pereira', 'João Silva', 'Maria Oliveira', 'Ana Souza'], 'CPF': ['123.456.789-00', '987.654.321-00', '111.222.333-44', '123.456.789-00', '987.654.321-00', '444.555.666-77'],
    'Cargo': ['Analista Financeiro', 'Gerente de Vendas', 'Estagiário', 'Analista Financeiro', 'Gerente de Vendas', 'Analista de RH'],
    'Departamento/Setor': ['Financeiro', 'Comercial', 'TI', 'Financeiro', 'Comercial', 'Recursos Humanos'], 'Centro de Custo': ['FIN-01', 'COM-01', 'TEC-01', 'FIN-01', 'COM-01', 'RH-01'],
    'Tipo Contrato': ['CLT', 'CLT', 'Estágio', 'CLT', 'CLT', 'CLT'], 'Data Admissão': ['01/01/2020', '15/03/2018', '01/08/2025', '01/01/2020', '15/03/2018', '20/10/2025'],
    'Data Demissão': [None, None, None, None, '31/10/2025', None], 'Motivo Demissão': [None, None, None, None, 'Pedido de Demissão', None],
    'Salário Bruto': [5000, 8500, 1500, 5000, 8500, 4500], 'Benefícios': [1200, 1800, 400, 1200, 1800, 1100],
    'Salário + Encargos': [6800, 11300, 1900, 6800, 11300, 6100], 'Status do Vínculo': ['Ativo', 'Ativo', 'Ativo', 'Ativo', 'Desligado', 'Ativo'],
    'Carga Horária': ['40h', '44h', '30h', '40h', '44h', '40h'], 'Observações': [None, None, None, None, 'Demitiu-se', 'Nova contratação']
})
df_dre = pd.DataFrame({
    'Mês/Ano Ref.': ['09/2025', '10/2025'], 'Receita Bruta': [100000, 125000], 'Deduções': [10000, 15000],
    'Receita Líquida': [90000, 110000], 'Custos': [40000, 55000], 'Despesas Op.': [20000, 22000],
    'Resultado Financeiro': [-2000, -1500], 'Lucro/Prejuízo': [28000, 31500]
})
df_pagamentos = pd.DataFrame({
    'Mês/Ano Ref.': ['09/2025', '09/2025', '09/2025', '10/2025', '10/2025', '10/2025'],
    'Fornecedor/Beneficiário': ['Aluguel Comercial Ltda', 'Fornecedor de Software SA', 'Agência de Marketing', 'Aluguel Comercial Ltda', 'Fornecedor de Matéria-Prima', 'Serviços de Contabilidade'],
    'Tipo Despesa': ['Aluguel', 'Software', 'Marketing', 'Aluguel', 'Matéria-Prima', 'Serviços'],
    'Valor': [5000, 1500, 2500, 5000, 12000, 1800], 'Data Pagamento': ['05/09/2025', '10/09/2025', '15/09/2025', '05/10/2025', '12/10/2025', '20/10/2025'],
    'Forma Pagamento': ['Boleto', 'Cartão de Crédito', 'PIX', 'Boleto', 'Transferência', 'PIX']
})

# --- NOVO BLOCO DE DADOS: "Dados Contábeis" ---
df_dados_contabeis = pd.DataFrame({
    'Mês/Ano Ref.': ['09/2025', '09/2025', '09/2025', '09/2025', '10/2025', '10/2025', '10/2025', '10/2025'],
    'Tipo (Ativo/Passivo)': ['Ativo', 'Ativo', 'Passivo', 'Passivo', 'Ativo', 'Ativo', 'Passivo', 'Passivo'],
    'Conta/Descrição': ['Caixa', 'Estoque', 'Fornecedores', 'Empréstimos', 'Caixa', 'Estoque', 'Fornecedores', 'Empréstimos'],
    'Valor': [50000, 80000, 45000, 25000, 65000, 70000, 30000, 25000]
})

# --- DataFrames restantes (APENAS CABEÇALHOS) ---
df_controles_mes = pd.DataFrame(columns=['Mês/Ano Ref.', 'Tipo de Controle', 'Descrição', 'Valor'])
df_eventos_mes = pd.DataFrame(columns=['Mês/Ano Ref.', 'Data', 'Descrição do Evento', 'Impacto'])
df_comunicacoes = pd.DataFrame(columns=['Mês/Ano Ref.', 'Data', 'Tipo de Comunicação', 'Descrição', 'Responsável'])
df_fase_adm = pd.DataFrame(columns=['Mês/Ano Ref.', 'Data', 'Descrição da Atividade', 'Status'])
df_andamentos = pd.DataFrame(columns=['Mês/Ano Ref.', 'Data', 'Evento/Movimento', 'Observações'])
df_incidentes = pd.DataFrame(columns=['Mês/Ano Ref.', 'Data', 'Tipo de Incidente', 'Descrição', 'Resultado'])

try:
    with pd.ExcelWriter(nome_arquivo_saida, engine='openpyxl') as writer:
        df_funcionarios.to_excel(writer, sheet_name='Quadro de Funcionários', index=False)
        df_dados_contabeis.to_excel(writer, sheet_name='Dados Contábeis', index=False) # Adicionamos a escrita
        df_dre.to_excel(writer, sheet_name='DRE', index=False)
        df_pagamentos.to_excel(writer, sheet_name='Controle de Pagamentos', index=False)
        df_controles_mes.to_excel(writer, sheet_name='Controles do Mês', index=False)
        df_eventos_mes.to_excel(writer, sheet_name='Eventos do Mês', index=False)
        df_comunicacoes.to_excel(writer, sheet_name='Comunicações Processuais', index=False)
        df_fase_adm.to_excel(writer, sheet_name='Relatório Fase Administrativa', index=False)
        df_andamentos.to_excel(writer, sheet_name='Relatório Andamentos', index=False)
        df_incidentes.to_excel(writer, sheet_name='Relatório Incidentes', index=False)
    print(f"Arquivo '{nome_arquivo_saida}' recriado com sucesso, agora com dados na aba 'Dados Contábeis'.")
except Exception as e:
    print(f"Ocorreu um erro inesperado ao criar o arquivo: {e}")