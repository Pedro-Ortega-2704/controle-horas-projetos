import streamlit as st
import pandas as pd
from datetime import date
arquivo = "dados/lancamentos.csv"

st.title("Controle de horas por projetos")
st.write("Sistema de lançamento de horas para equipes de engenharia e gestão de projetos.")

st.header("Lançar Horas")

with st.form("Form_lançamento"):
    profissional = st.text_input("Nome do profissional")
    projeto = st.text_input("Nome do projeto")
    data = st.date_input("Data", value=date.today())
    horas = st.number_input("Horas trabalhadas", min_value=0.5, max_value=24.0, step=0.5)
    descricao = st.text_area("Descrição do trabalho realizado")
    enviar = st.form_submit_button("Salvar Lançamento")

    if enviar:
        if not profissional or not projeto:
            st.warning("Preencha o profissional e o projeto antes de salvar.")
        else:
            novo = pd.DataFrame([{
                "profissional": profissional,
                "projeto": projeto,
                "data": data,
                "horas": horas,
                "descricao": descricao
            }])
            try:
                atual = pd.read_csv(arquivo)
                dados = pd.concat([atual,novo], ignore_index=True)
            except (FileNotFoundError, pd.errors.EmptyDataError):
                dados = novo
            dados.to_csv(arquivo, index=False)
            st.success(f"Lançamento salvo: {horas}h de {profissional} no projeto {projeto}.")

st.header("Consulta de Lançamentos")
try:
    dados = pd.read_csv(arquivo)
except (FileNotFoundError, pd.errors.EmptyDataError):
    dados = pd.DataFrame()

if dados.empty:
    st.info("Nenhum lançamento salvo ainda. Use o formulario acima para lançar as primeiras horas.")
else:
        st.dataframe(dados, width="stretch")

        st.subheader("Total de horas por projetos")
        por_projetos = dados.groupby("projeto")["horas"].sum()
        st.bar_chart(por_projetos)

        st.subheader("Total de horas por profissional")
        por_profissional = dados.groupby("profissional")["horas"].sum()
        st.dataframe(por_profissional)