
import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="Rogério Sá de Macedo | Engenharia de IA",
    page_icon="🤖",
    layout="wide"
)

# Estilo visual
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    a {
        text-decoration: none;
    }
</style>
""", unsafe_allow_html=True)

# Cabeçalho
st.title("Rogério Sá de Macedo")
st.subheader("Engenharia de IA | Ciência de Dados | Desenvolvimento de Soluções Inteligentes")

st.markdown(
    "📍 Ribeirão Preto – SP | "
    "[LinkedIn](https://www.linkedin.com/in/rogerio-macedo-11201229/) | "
    "[GitHub](https://github.com/Rogersamacedo)"
)

st.divider()

# Sobre
st.header("Sobre mim")

st.write("""
Profissional de tecnologia com experiência em suporte técnico, sistemas,
análise de dados e desenvolvimento de soluções. Minha trajetória combina
conhecimento de negócio, visão analítica e aprendizado contínuo em tecnologia.

Atualmente direciono minha atuação para Engenharia de Inteligência Artificial,
com estudos e projetos envolvendo Python, modelos de linguagem, agentes
inteligentes, LangChain, LangGraph, análise de dados e visão computacional.

Tenho interesse em transformar dados e tecnologia em soluções práticas,
capazes de apoiar processos, análises e tomadas de decisão.
""")

# Competências
st.header("Competências técnicas")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**Inteligência Artificial**")
    st.write("""
    - IA generativa
    - Engenharia de prompts
    - Agentes e multiagentes
    - LangChain e LangGraph
    - LangSmith
    - Visão computacional
    """)

with col2:
    st.markdown("**Dados e programação**")
    st.write("""
    - Python
    - Pandas e NumPy
    - SQL
    - BigQuery
    - Machine Learning
    - Streamlit
    """)

with col3:
    st.markdown("**Tecnologia e infraestrutura**")
    st.write("""
    - Java e Spring Boot
    - APIs REST
    - Docker
    - Git e GitHub
    - Linux / Debian
    - PostgreSQL e SQLite
    """)

st.divider()

# Experiência
st.header("Experiência profissional")

st.markdown("""
**Analista de Suporte – Simus Tecnologia**  
*Janeiro/2021 – Maio/2023*

Atuação em suporte a sistemas e atendimento de demandas técnicas.

**Analista Service Desk Sênior – Socin Soluções Comerciais Integradas**  
*2011 – 2020*

Experiência em suporte técnico, atendimento, análise e resolução de incidentes
em ambientes corporativos.
""")

st.divider()

# Projetos
st.header("Projetos e aplicações")

st.markdown("""
**Caso ENEM – Análise de dados educacionais**  
Projeto de análise de dados com Power BI e utilização de agente de IA,
explorando indicadores e vulnerabilidades educacionais.

[Consultar repositório no GitHub](https://github.com/Rogersamacedo/caso-enem)

**DeliveryTech – Desenvolvimento de aplicação**  
Projeto acadêmico envolvendo Java, Spring Boot, Maven, testes e práticas
de desenvolvimento.

[Consultar repositório no GitHub](https://github.com/Rogersamacedo/deliverytech)

**Desafio AI Engineer – Artefact**  
Desenvolvimento de solução com agente de IA, organização de dados,
consultas e validações.

**TelecomX – Análise de churn**  
Projeto de análise de dados voltado à investigação de cancelamento de clientes.

[Consultar repositório no GitHub](https://github.com/Rogersamacedo/TelecomX)

**Detecção de fraudes em cartões de crédito**  
Projeto de Machine Learning aplicado à identificação de transações suspeitas.

[Consultar repositório no GitHub](https://github.com/Rogersamacedo/credit-card-fraud)

**Fundamentos de Modelos Multimodais**  
Estudos e aplicações envolvendo modelos capazes de trabalhar com diferentes
modalidades de dados.

[Consultar repositório no GitHub](https://github.com/Rogersamacedo/Fundamentos-de-Modelos-Multimodais)
""")

st.divider()

# Formação acadêmica
st.header("Formação acadêmica")

st.markdown("""
- **MBA em Data Science & Analytics** – USP
- **Pós-graduação em Análise de Dados, Big Data e Inteligência Competitiva** – Descomplica (2021)
- **Pós-graduação em Controladoria e Finanças** – Estácio (2016)
- **Administração** – Estácio (2014)
""")

st.divider()

# Cursos e certificações
st.header("Formação complementar")

cursos = [
    ("Fundação FAT", "Bootcamp Arquitetura de Sistemas", "120 horas – Concluído e aprovado | Certificado emitido"),
    ("CECIERJ", "Ciência de Dados", "180 horas – Concluído e aprovado | Certificado pendente"),
    ("White Cube", "AI Talent Academy", "80 horas – Certificado emitido"),
    ("Matera", "DevOps", "20 horas – Certificado emitido"),
    ("Agência Espacial Brasileira", "Linguagem C++", "20 horas – Certificado emitido"),
]

for instituicao, curso, status in cursos:
    st.markdown(f"**{curso} – {instituicao}**  \n{status}")

st.divider()

# Contato
st.header("Vamos conversar?")

st.write("""
Estou aberto a oportunidades nas áreas de Engenharia de IA, Ciência de Dados
e desenvolvimento de soluções tecnológicas.
""")

col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "Meu LinkedIn",
        "https://www.linkedin.com/in/rogerio-macedo-11201229/"
    )

with col2:
    st.link_button(
        "Meu GitHub",
        "https://github.com/Rogersamacedo"
    )

st.caption("Portfólio profissional – Rogério Sá de Macedo")
