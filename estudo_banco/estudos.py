# dia 01 estudo banco de dados

import datetime

import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
from dateutil.relativedelta import relativedelta
import os

# página inicial
# Configuração da página
st.set_page_config(page_title='Estudo de banco de dados',page_icon= '📊', layout = 'wide', initial_sidebar_state ='auto', menu_items = None)

# Configuração do banco de dados

DB_USER = 'postgres'
DB_PASS = 'admin123' # Minha senha
DB_HOST = 'localhost'
DB_PORT = '5432'
DB_NAME = 'controle_financeiro'

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL)

def init_db_teste():

    try:
        with engine.begin() as conn:
            #Tabela de teste
            conn.execute(text('''CREATE TABLE IF NOT EXISTS teste (nome VARCHAR(50) PRIMARY KEY)'''))
            st.success('Banco de dados conectado e tabela criada com sucesso!')
    except Exception as e:
        st.error('Erro ao conectar ao banco de dados:' + str(e))
        st.stop()

def salvar_nome(nome_digitado):
    try:
        with engine.begin() as conn:
            conn.execute(text('''INSERT INTO teste (nome) VALUES (:nome)'''), {'nome': nome_digitado})
            st.success(f'Nome {nome_digitado} salvo com sucesso!')
    except Exception as e:
        st.error('Erro ao conectar ao banco de dados:' + str(e))
        st.stop()

#incialização do banco de dados
init_db_teste()

#Criação do dataframe
df = pd.read_sql("SELECT*FROM teste", engine)
# Criação da sidebar
st.sidebar.header('Menu principal')
# opção da sidebar
opcao = st.sidebar.radio("Escolha",['Calculadora', 'Teste de Nome','Laboratório de Loops', 'Dataframes','Ajuda'])
# lógica de operação da sidebar
st.divider()

if opcao == 'Calculadora':
    st.header('Calculadora simples')
    num1 = st.number_input('Digite o numero 1:', format ='%.2f')
    num2 = st.number_input('Digite o numero 2:', format ='%.2f')
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button('➕'):
            resultado = num1 + num2
            st.success(f'O resultado da soma é: {resultado:.2f}')
    with col2:   
        if st.button('➖'):
            resultado = num1 - num2
            st.success(f'O resultado da subtração é: {resultado:.2f}')
    with col3: 
        if st.button('✖️'):
            resultado = num1*num2
            st.success(f'O resultado da multiplicação é: {resultado:.2f}')
    with col4: 
        if st.button('➗'):
            if num2 !=0:
                resultado = num1/num2
                st.success(f'O resultado da divisão é: {resultado:.2f}')
            else:
                st.error('Erro: não é possível dividir por zero.') 

elif opcao == 'Teste de Nome':
    with st.form('Nome digitado'):
        nome_digitado = st.text_input('Digite um nome:')
        submit_button = st.form_submit_button('Salvar nome')
        if submit_button:
            salvar_nome(nome_digitado)

elif opcao == 'Laboratório de Loops':
    st.header('Laboratório de loops')
    #Data atual
    data_atual = datetime.date.today()
    st.write('Hoje é:', data_atual.strftime('%d/%m/%Y'))

    numero_de_parcelas = st.number_input('Quantas parcelas?', min_value= 0, max_value=12, step=1, key='num_parcelas')

    for i in range(1, int(numero_de_parcelas) + 1):
        
        data_parcela = data_atual + relativedelta(months=i)
    if data_parcela == 0:
        st.write('Hoje')
    else:
        st.write(f'Daqui a {i} mes(ses), será: {data_parcela.strftime("%d/%m/%Y")}')
        #FALTA RESOLVER O CASOI PARA O HOJE

elif opcao == 'Dataframes':
    st.header('Filtros de Dataframes')

    with st.form('Filtro de nome'):
        texto_digitado = st.text_input('Digite um nome para pesquisar')
        submit_button = st.form_submit_button('Filtrar')
    if submit_button:
        df_filtrado = df[df['nome'] == texto_digitado]
        st.dataframe(df_filtrado)
    st.divider()
    st.dataframe(df)

elif opcao == 'Ajuda':
    st.write('Desenvolvido por Wyndam Baxter Cardoso')
    