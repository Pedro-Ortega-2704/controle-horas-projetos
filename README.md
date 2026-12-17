# Controle de Horas por Projeto

Sistema simples de controle de horas por projeto para empresas de engenharia e gestão de projetos, feito em Python com Streamlit.

## O problema

Em uma empresa de engenharia e gestão de projetos, o dia a dia gira em torno de horas, pessoas e tecnologia. Sem um controle organizado, fica difícil saber quantas horas cada profissional dedicou a cada projeto e sem isso, o gestor não enxerga quanto cada projeto está consumindo da equipe, o que atrapalha prazos, custos e planejamento.

## A solução

Uma aplicação web simples, em uma única tela, com duas partes:

- **Lançamento de horas**: formulário com profissional, projeto, data, horas e descrição, com validação dos campos obrigatórios. Cada lançamento é salvo em `dados/lancamentos.csv`.
- **Consulta de lançamentos**: tabela com todos os registros, gráfico de barras com o total de horas por projeto e total de horas por profissional, calculados com `groupby` do pandas.

## Tecnologias

- Python
- Streamlit (interface web)
- pandas (leitura, gravação e agrupamento dos dados em CSV)

## Como instalar

Pré-requisito: Python instalado.

```bash
git clone https://github.com/Pedro-Ortega-2704/controle-horas-projetos.git
cd controle-horas-projetos
pip install -r requirements.txt
```

## Como rodar

```bash
python -m streamlit run app.py
```

A aplicação abre no navegador, em `http://localhost:8501`. Os lançamentos de exemplo já vêm no arquivo `dados/lancamentos.csv` para a consulta não começar vazia.

## Estrutura do projeto

```
controle-horas-projetos/
├── app.py                  # aplicação Streamlit (formulário + consulta)
├── requirements.txt        # dependências (streamlit, pandas)
└── dados/
    └── lancamentos.csv     # lançamentos de horas salvos
```

## O que aprendi

Este projeto foi desenvolvido como exercício técnico, em etapas com branches e pull requests organizados: primeiro a estrutura inicial, depois o formulário de lançamento salvando em CSV, e por fim a consulta com totais por projeto e profissional. Aprendi a validar campos de formulário, tratar arquivo vazio ou inexistente e agrupar dados com `groupby` para responder perguntas de gestão.