import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Dashboard de dados empregratícios",
    page_icon=":bar_chart:",
    layout="wide",
)

df = pd.read_csv("https://raw.githubusercontent.com/vqrca/dashboard_salarios_dados/refs/heads/main/dados-imersao-final.csv")

# Filtros
st.sidebar.header("Filtros")

area_disponiveis = df["cargo"].unique()
area = st.sidebar.multiselect(
    "Selecione a área de atuação",
    area_disponiveis,
    default=area_disponiveis,
)

ano_disponiveis = df["ano"].unique()
ano = st.sidebar.multiselect(
    "Selecione o ano",
    ano_disponiveis,
    default=ano_disponiveis,
)

senioridade_disponiveis = df["senioridade"].unique()
senioridade = st.sidebar.multiselect(
    "Selecione a senioridade",
    senioridade_disponiveis,
    default=senioridade_disponiveis,
)

tipos_contratacao_disponiveis = df["contrato"].unique()
tipos_contratacao = st.sidebar.multiselect(
    "Selecione o tipo de contratação",
    tipos_contratacao_disponiveis,
    default=tipos_contratacao_disponiveis,
)

tamanho_empresa_disponiveis = df["tamanho_empresa"].unique()
tamanho_empresa = st.sidebar.multiselect(
    "Selecione o tamanho da empresa",
    tamanho_empresa_disponiveis,
    default=tamanho_empresa_disponiveis,
)


#Opção para escolher o número de colunas para os gráficos
st.sidebar.header("Layout dos Gráficos")
num_colunas = st.sidebar.slider(
    "Quantidade de colunas para exibição dos gráficos",
    min_value=1,
    max_value=3,
    value=2
)

# Filtrando os dados
df_filtrado = df[
    (df["cargo"].isin(area)) &
    (df["ano"].isin(ano)) &
    (df["senioridade"].isin(senioridade)) &
    (df["contrato"].isin(tipos_contratacao)) &
    (df["tamanho_empresa"].isin(tamanho_empresa))
]

# NOVO: Opções de customização de gráficos
st.sidebar.header("Customização dos Gráficos")
tipo_grafico_cargo = st.sidebar.selectbox(
    "Tipo de gráfico para cargos",
    ["Barra", "Pizza"]
)
tipo_grafico_ano = st.sidebar.selectbox(
    "Tipo de gráfico para anos",
    ["Linha", "Barra"]
)
tipo_grafico_senioridade = st.sidebar.selectbox(
    "Tipo de gráfico para senioridade",
    ["Barra", "Pizza"]
)

cargo_options = df["cargo"].unique()
default_cargo = df_filtrado["cargo"].mode()[0] if not df_filtrado.empty else cargo_options[0]
default_index = list(cargo_options).index(default_cargo)
tipo_cargo = st.sidebar.selectbox(
    "Selecione o tipo de cargo para análise da média de sálario por país",
    cargo_options,
    index=default_index
)

# Título do Dashboard
st.title("Dashboard de Dados Empregatícios")
st.markdown("Este dashboard permite analisar dados de salários e contratações em diferentes áreas de atuação, anos, senioridades, tipos de contratação e tamanhos de empresas.")

def criar_metricas_dashboard(df_filtrado):
    """Cria métricas do dashboard de forma automatizada"""

    # Configuração das métricas
    metricas_config = [
        {
            "titulo": "Total de Registros",
            "valor": len(df_filtrado) if not df_filtrado.empty else 0,
            "formato": "numero"
        },
        {
            "titulo": "Média Salarial",
            "valor": df_filtrado["salario"].mean() if not df_filtrado.empty else 0,
            "formato": "moeda"
        },
        {
            "titulo": "Mínimo Salarial",
            "valor": df_filtrado["salario"].min() if not df_filtrado.empty else 0,
            "formato": "moeda"
        },
        {
            "titulo": "Máximo Salarial",
            "valor": df_filtrado["salario"].max() if not df_filtrado.empty else 0,
            "formato": "moeda"
        },
        {
            "titulo": "Cargo mais frequente",
            "valor": df_filtrado["cargo"].mode()[0] if not df_filtrado.empty and len(
                df_filtrado["cargo"].mode()) > 0 else "N/A",
            "formato": "texto"
        },
    ]

    # Criar colunas dinamicamente
    colunas = st.columns(len(metricas_config))

    # Aplicar métricas
    for i, metrica in enumerate(metricas_config):
        with colunas[i]:
            if metrica["formato"] == "moeda":
                valor_formatado = f"{metrica['valor']:,.2f}" if metrica['valor'] != 0 else "N/A"
            elif metrica["formato"] == "numero":
                valor_formatado = f"{metrica['valor']:,}"
            else:
                valor_formatado = metrica['valor']

            st.metric(metrica["titulo"], valor_formatado)

# Gráficos
def criar_grafico_salarial(df_filtrado, tipo_grafico):
    """Cria um gráfico customizável de média salarial por cargo (top 10 cargos mais frequentes)"""
    if not df_filtrado.empty:
        # Seleciona os 10 cargos mais frequentes
        top_cargos = df_filtrado["cargo"].value_counts().nlargest(10).index
        dados = df_filtrado[df_filtrado["cargo"].isin(top_cargos)].groupby("cargo")["salario"].mean().reset_index()
        if tipo_grafico == "Barra":
            grafico = px.bar(
                dados,
                x="cargo",
                y="salario",
                title="Média Salarial por Cargo (Top 10)",
                labels={"cargo": "Cargo", "salario": "Média Salarial"},
                color="cargo",
                color_discrete_sequence=px.colors.qualitative.Plotly
            )
        else:  # Pizza
            grafico = px.pie(
                dados,
                names="cargo",
                values="salario",
                title="Média Salarial por Cargo (Top 10)",
                color_discrete_sequence=px.colors.qualitative.Plotly
            )
        st.plotly_chart(grafico, use_container_width=True)
    else:
        st.warning("Nenhum dado disponível para o gráfico.")

def criar_grafico_salarial_ano(df_filtrado, tipo_grafico):
    """Cria um gráfico customizável de média salarial por ano"""
    if not df_filtrado.empty:
        dados = df_filtrado.groupby("ano")["salario"].mean().reset_index()
        if tipo_grafico == "Linha":
            grafico = px.line(
                dados,
                x="ano",
                y="salario",
                title="Média Salarial por Ano",
                labels={"ano": "Ano", "salario": "Média Salarial"},
                color_discrete_sequence=px.colors.qualitative.Plotly
            )
        else:  # Barra
            grafico = px.bar(
                dados,
                x="ano",
                y="salario",
                title="Média Salarial por Ano",
                labels={"ano": "Ano", "salario": "Média Salarial"},
                color="ano",
                color_discrete_sequence=px.colors.qualitative.Plotly
            )
        st.plotly_chart(grafico, use_container_width=True)
    else:
        st.warning("Nenhum dado disponível para o gráfico.")

def criar_grafico_senioridade_salario(df_filtrado, tipo_grafico_senioridade):
    """Cria um gráfico de salário médio por nível de senioridade"""
    if not df_filtrado.empty:
        dados = df_filtrado.groupby("senioridade")["salario"].mean().reset_index()
        if tipo_grafico_senioridade == "Pizza":
            grafico = px.pie(
                dados,
                names="senioridade",
                values="salario",
                title="Salário Médio por Nível de Senioridade",
                labels={"senioridade": "Nível de Senioridade", "salario": "Salário Médio"},
                color_discrete_sequence=px.colors.qualitative.Plotly
            )
        else:  # Barra
            grafico = px.bar(
                dados,
                x="senioridade",
                y="salario",
                title="Salário Médio por Nível de Senioridade",
                labels={"senioridade": "Nível de Senioridade", "salario": "Salário Médio"},
                color="senioridade",
                color_discrete_sequence=px.colors.qualitative.Plotly
            )
        st.plotly_chart(grafico, use_container_width=True)
    else:
        st.warning("Nenhum dado disponível para o gráfico.")

def criar_tabela_dados(df_filtrado):
    """Cria uma tabela de dados filtrados com visualização customizável"""
    if not df_filtrado.empty:
        st.dataframe(df_filtrado)
    else:
        st.warning("Nenhum dado disponível para exibição na tabela.")

def criar_grafico_tipo_contratacao(df_filtrado):
    """Cria um gráfico de salário médio por tipo de contratação"""
    if not df_filtrado.empty:
        dados = df_filtrado.groupby("contrato")["salario"].mean().reset_index()
        grafico = px.bar(
            dados,
            x="contrato",
            y="salario",
            title="Salário Médio por Tipo de Contratação",
            labels={"contrato": "Tipo de Contratação", "salario": "Salário Médio"},
            color="contrato",
            color_discrete_sequence=px.colors.qualitative.Plotly
        )
        st.plotly_chart(grafico, use_container_width=True)
    else:
        st.warning("Nenhum dado disponível para o gráfico.")

def criar_grafico_tamanho_empresa(df_filtrado):
    """Cria um gráfico de salário médio por tamanho da empresa"""
    if not df_filtrado.empty:
        dados = df_filtrado.groupby("tamanho_empresa")["salario"].mean().reset_index()
        grafico = px.bar(
            dados,
            x="tamanho_empresa",
            y="salario",
            title="Salário Médio por Tamanho da Empresa",
            labels={"tamanho_empresa": "Tamanho da Empresa", "salario": "Salário Médio"},
            color="tamanho_empresa",
            color_discrete_sequence=px.colors.qualitative.Plotly
        )
        st.plotly_chart(grafico, use_container_width=True)
    else:
        st.warning("Nenhum dado disponível para o gráfico.")

def criar_grafico_quanntidade_salario_medio_pais(df_filtrado, tipo_cargo):
    df_cargo = df_filtrado[df_filtrado['cargo'] == tipo_cargo].copy()
    contagem_e_salario_por_pais = df_cargo.groupby('residencia_iso3').agg(
        quantidade_cargo=('cargo', 'count'),
        media_salario_usd=('salario', 'mean')
    ).reset_index()

    grafico = px.choropleth(
        contagem_e_salario_por_pais,
        locations='residencia_iso3',
        locationmode='ISO-3',
        color='media_salario_usd',
        hover_name='residencia_iso3',
        hover_data=['quantidade_cargo', 'media_salario_usd'],
        title=f"Quantidade de Empregos e Média Salarial por País para o Cargo: {tipo_cargo}",
        color_continuous_scale=px.colors.sequential.Plasma,
        labels={'residencia_iso3': 'País', 'media_salario_usd': 'Média Salarial (USD)', 'quantidade_cargo': 'Quantidade de Empregos'}
    )
    st.plotly_chart(grafico, use_container_width=True)


# Exibição da tabela de dados filtrados
st.subheader("Dados estatísticos")
criar_metricas_dashboard(df_filtrado)

#Exibição dos gráficos em colunas dinâmicas
graficos = [
    {
        "titulo": "Gráfico de Quantidade de Empregos vs Média Salarial por País",
        "funcao": criar_grafico_quanntidade_salario_medio_pais,
        "args": (df_filtrado, tipo_cargo)  # Alterado para tupla com 1 argumento
    },
    {
        "titulo": "Gráfico de Média Salarial por Cargo",
        "funcao": criar_grafico_salarial,
        "args": (df_filtrado, tipo_grafico_cargo)
    },
    {
        "titulo": "Gráfico de Média Salarial por Ano",
        "funcao": criar_grafico_salarial_ano,
        "args": (df_filtrado, tipo_grafico_ano)
    },
    {
        "titulo": "Gráfico de Salário Médio por Nível de Senioridade",
        "funcao": criar_grafico_senioridade_salario,
        "args": (df_filtrado, tipo_grafico_senioridade)
    },
    {
        "titulo": "Gráfico de Salário Médio por Tipo de Contratação",
        "funcao": criar_grafico_tipo_contratacao,
        "args": (df_filtrado,)  # Alterado para tupla com 1 argumento
    },
    {
        "titulo": "Gráfico de Salário Médio por Tamanho da Empresa",
        "funcao": criar_grafico_tamanho_empresa,
        "args": (df_filtrado,)  # Alterado para tupla com 1 argumento
    },
]

cols = st.columns(num_colunas)
for i, grafico in enumerate(graficos):
    with cols[i % num_colunas]:
        st.subheader(grafico["titulo"])
        grafico["funcao"](*grafico["args"])


st.subheader("Tabela de Dados Filtrados")
criar_tabela_dados(df_filtrado)