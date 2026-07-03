import datetime
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
from dateutil.relativedelta import relativedelta
import os
from dotenv import load_dotenv
import plotly.express as px

# Carregar variáveis de ambiente
load_dotenv()

#Página inicial
st.set_page_config(page_title='Estoque de frutas',page_icon=None, layout = 'wide', initial_sidebar_state = 'auto', menu_items= None)

# Configuração do banco de dados

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

#String de conexão com o banco de dados

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

#Engine de Conexão com o banco de dados

engine = create_engine(DATABASE_URL)

# Função para criar a tabela de frutas

def init_database():
    try:
        with engine.begin() as conn:
            conn.execute(text('''CREATE TABLE IF NOT EXISTS frutas (
                id SERIAL PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                quantidade INTEGER NOT NULL
            )'''))
    except Exception as e:
        raise Exception(f"Erro ao inicializar o banco de dados: {str(e)}")
        
# Adição de frutas ao banco de dados

def adicionar_fruta(nome_fruta, quantidade_fruta):
    try:
        with engine.begin() as conn:
            query = text('''INSERT INTO frutas (nome, quantidade) values (:nome, :quantidade)''')
            conn.execute(query, {"nome": nome_fruta, "quantidade": quantidade_fruta})
    except Exception as e:
        raise Exception(f"Erro ao adicionar fruta: {str(e)}")
    
# Apagar banco de dados

def apagar_banco_dados(confirmacao: bool = False):
    if confirmacao:
        try:
            with engine.begin() as conn:
                conn.execute(text('''TRUNCATE TABLE frutas RESTART IDENTITY'''))
        except Exception as e:
            raise Exception(f"Erro ao apagar banco de dados: {str(e)}")
        
    

init_database()

# Sidebar

st.sidebar.header("Menu")

#opções da sidebar

opcao = st.sidebar.radio("Escolha uma opção", ["Adicionar fruta", "Visualizar estoque", "Ajuda"])

#menu de opções

if opcao == "Adicionar fruta":
    st.header("Adicionar fruta ao estoque.")
    st.divider()    

    with st.form(key= "Adicionar fruta"):
        nome_fruta = st.text_input("Nome da fruta:")
        quantidade_fruta = st.number_input("Quantidade:", min_value=1, step= 1)
        submit_button = st.form_submit_button("Adicionar")

    try:
        if submit_button:
            if nome_fruta.strip() == "":
                st.warning("Preencha o nome da fruta.")
            elif not nome_fruta.replace(" ","").isalpha():
                st.warning("O nome da fruta não pode ser um número.")
            else:
                adicionar_fruta(nome_fruta, quantidade_fruta)
                st.success("Fruta adicionada com sucesso!")
    except Exception as e:
            st.error("Erro ao adicionar fruta: " + str(e))

elif opcao == "Visualizar estoque":

    st.header("Estoque de frutas")
    st.divider()

    with st.spinner("Carregando estoque..."):
        df_estoque = pd.read_sql("SELECT * FROM frutas", engine)
        st.dataframe(df_estoque, width='stretch')

        # Gráfico com as frutas e suas quantidades

        bar1 = px.bar(df_estoque, x='nome', y='quantidade', title='Quantidade de frutas em estoque', labels={'nome': 'Fruta', 'quantidade': 'Quantidade'})
        st.plotly_chart(bar1, width='stretch')


elif opcao == "Ajuda":

    st.header("Ajuda")
    st.divider()

    # Botão para apagar o banco de dados:
    
        
    confirmacao = st.checkbox("Apagar banco de dados?")
    
    if confirmacao:
        with st.form("Apagar banco de dados"):
            apagar_banco = st.form_submit_button("Apagar banco de dados?")
            if apagar_banco:
                try:
                    apagar_banco_dados(apagar_banco)
                    st.success("Banco de dados apagado com sucesso!")
                except Exception as e:
                    st.error("Erro ao apagar banco de dados: " + str(e))


