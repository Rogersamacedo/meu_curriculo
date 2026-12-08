
import streamlit as st

st.set_page_config(
    page_title="Rogério Sá de Macedo | Engenharia de IA",
    page_icon="🤖",
    layout="wide"
)

# Identidade visual
st.markdown("""
<style>
    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    [data-testid="stMetric"] {
        background: rgba(128, 128, 128, 0.08);
        padding: 15px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Cabeçalho
st.title("Rogério Sá de Macedo")
st.subheader("Engenharia de Inteligência Artificial")
st.markdown(
    "Agentes inteligentes • IA Generativa • Ciência de Dados • Visão Computacional"
)

st.markdown(
    "📍 Ribeirão Preto – SP  |  "
    "📧 [st.markdown(
    "[📧 E-mail](https://outlook.live.com/mail/0/deeplink/compose?to=rogersamacedo%40hotmail.com)" |  "
    "🔗 [LinkedIn](https://www.linkedin.com/in/rogerio-macedo-11201229/)  |  "
    "💻 [GitHub](https://github.com/Rogersamacedo)"
)

st.divider()

# Navegação
secao = st.radio(
    "Navegue pelo portfólio",
    [
        "Apresentação",
        "Competências",
        "Experiência",
        "Projetos",
        "Formação",
        "Contato"
    ],
    horizontal=True
)

st.divider()

# APRESENTAÇÃO
if secao == "Apresentação":

    st.header("Perfil profissional")

    st.write("""
    Profissional de tecnologia com experiência em suporte técnico,
    implantação de sistemas, análise de dados e desenvolvimento de soluções.

    Atualmente direciono minha carreira para Engenharia de Inteligência
    Artificial, com foco no desenvolvimento de aplicações inteligentes,
    agentes autônomos e soluções baseadas em modelos de linguagem.

    Minha trajetória combina experiência em ambientes corporativos,
    visão de negócio e conhecimentos técnicos em Python, análise de dados,
    IA generativa, frameworks de agentes e visão computacional.

    Busco transformar problemas reais em soluções tecnológicas,
    integrando dados, automação e inteligência artificial.
    """)

    st.subheader("Áreas de atuação")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Foco principal", "Engenharia de IA")

    with c2:
        st.metric("Experiência profissional", "Tecnologia")

    with c3:
        st.metric("Formação complementar recente", "420 horas")

# COMPETÊNCIAS
elif secao == "Competências":

    st.header("Competências técnicas")

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Inteligência Artificial")
        st.markdown("""
        - IA Generativa e Engenharia de Prompts
        - Agentes inteligentes e multiagentes
        - LangChain
        - LangGraph
        - LangSmith
        - Machine Learning
        - Deep Learning
        - Visão Computacional
        - OpenCV e YOLO
        """)

        st.subheader("Programação")
        st.markdown("""
        - Python
        - Java
        - C++
        - SQL
        - APIs REST
        """)

    with c2:
        st.subheader("Dados e Analytics")
        st.markdown("""
        - Pandas e NumPy
        - BigQuery
        - MySQL
        - PostgreSQL
        - SQLite
        - Power BI
        - Streamlit
        - Visualização e tratamento de dados
        """)

        st.subheader("Infraestrutura e ferramentas")
        st.markdown("""
        - Linux / Debian
        - Docker
        - Git e GitHub
        - Oracle Cloud Infrastructure
        - Spring Boot
        - Maven
        """)

# EXPERIÊNCIA
elif secao == "Experiência":

    st.header("Experiência profissional")

    st.subheader("Instituto ECOA – PUC-Rio")
    st.markdown("**Técnico Residente em Análise de Dados | Agosto a Novembro de 2025**")
    st.markdown("""
    - Participação em residência tecnológica voltada à análise de dados.
    - Desenvolvimento de três projetos com Looker Studio.
    - Utilização de Python, Pandas, NumPy, SQL e BigQuery.
    - Tratamento, análise e visualização de dados para geração de insights.
    """)

    st.divider()

    st.subheader("Simus Tecnologia")
    st.markdown("**Analista de Suporte Pleno | Janeiro de 2021 a Maio de 2023**")
    st.markdown("""
    - Suporte técnico a sistemas e aplicações corporativas.
    - Instalação, configuração e parametrização de sistemas.
    - Atendimento e resolução de demandas técnicas de clientes.
    """)

    st.divider()

    st.subheader("SOCIN – Soluções Comerciais Integradas")
    st.markdown("**Analista Service Desk Sênior | 2011 a 2020**")
    st.markdown("""
    - Suporte técnico em ambientes corporativos.
    - Implantação e parametrização de sistemas.
    - Atuação em atendimento, análise e resolução de incidentes.
    """)

# PROJETOS
elif secao == "Projetos":

    st.header("Projetos e aplicações")

    st.write("""
    Projetos desenvolvidos durante minha trajetória de formação e
    desenvolvimento profissional, envolvendo inteligência artificial,
    dados, visão computacional e desenvolvimento de software.
    """)

    projetos = [
        (
            "Caso ENEM",
            "Análise de dados educacionais, indicadores de vulnerabilidade "
            "e utilização de agente de IA."
        ),
        (
            "Desafio AI Engineer – Artefact",
            "Desenvolvimento de solução com agente de IA, consultas "
            "estruturadas, regras e validações."
        ),
        (
            "TelecomX – Churn",
            "Análise de dados e investigação de fatores associados "
            "ao cancelamento de clientes."
        ),
        (
            "Detecção de fraudes em cartões",
            "Aplicação de técnicas de Machine Learning para identificação "
            "de transações potencialmente fraudulentas."
        ),
        (
            "Desafios de Visão Computacional",
            "Experimentos com processamento de imagens, OpenCV e "
            "modelos de detecção de objetos."
        ),
        (
            "Modelos Multimodais",
            "Estudos e aplicações envolvendo modelos de inteligência "
            "artificial multimodais."
        ),
        (
            "DeliveryTech",
            "Projeto de desenvolvimento de aplicação com Java, "
            "Spring Boot e práticas de engenharia de software."
        ),
        (
            "Agentes de IA",
            "Estudos e aplicações envolvendo frameworks e arquiteturas "
            "de agentes inteligentes."
        )
    ]

    for nome, descricao in projetos:
        with st.expander(nome):
            st.write(descricao)

    st.markdown(
        "**Explore os códigos e demais projetos:** "
        "[GitHub – Rogersamacedo](https://github.com/Rogersamacedo)"
    )

# FORMAÇÃO
elif secao == "Formação":

    st.header("Formação acadêmica")

    st.markdown("""
    - **MBA em Data Science & Analytics** – USP/ESALQ (em andamento)
    - **Pós-graduação em Análise de Dados, Big Data e Inteligência Competitiva**
      – Descomplica (2021)
    - **Pós-graduação em Controladoria e Finanças** – Estácio (2016)
    - **Graduação em Administração** – Estácio (2014)
    """)

    st.divider()

    st.header("Formação complementar")

    cursos = [
        ("Fundação FAT", "Bootcamp Arquitetura de Sistemas",
         "120 horas | Concluído e aprovado | Certificado emitido"),
        ("CECIERJ", "Ciência de Dados",
         "180 horas | Concluído e aprovado | Certificado pendente"),
        ("White Cube", "AI Talent Academy",
         "80 horas | Certificado emitido"),
        ("Matera", "DevOps",
         "20 horas | Certificado emitido"),
        ("Agência Espacial Brasileira", "Linguagem C++",
         "20 horas | Certificado emitido")
    ]

    for instituicao, curso, situacao in cursos:
        st.markdown(f"**{curso} – {instituicao}**")
        st.caption(situacao)

    st.divider()

    st.subheader("Outras formações e certificações")

    st.markdown("""
    - Oracle Cloud Infrastructure Foundations Associate
    - Google Education – Gemini AI for Students
    - Artificial Intelligence Fundamentals – IBM
    - Cloud Aplicada – Venturus
    - Oracle Next Education – Ciência de Dados
    """)

# CONTATO
elif secao == "Contato":

    st.header("Vamos conversar?")

    st.write("""
    Tenho interesse em oportunidades na área de Engenharia de IA,
    desenvolvimento de agentes inteligentes e soluções baseadas em dados.
    """)

    st.markdown("""
    📍 Ribeirão Preto – SP

    📧 [st.markdown(
    "[📧 E-mail](https://outlook.live.com/mail/0/deeplink/compose?to=rogersamacedo%40hotmail.com)

    🔗 [LinkedIn](https://www.linkedin.com/in/rogerio-macedo-11201229/)

    💻 [GitHub](https://github.com/Rogersamacedo)
    """)

    st.link_button(
        "Visitar meu LinkedIn",
        "https://www.linkedin.com/in/rogerio-macedo-11201229/"
    )

    st.link_button(
        "Visitar meu GitHub",
        "https://github.com/Rogersamacedo"
    )

st.divider()

st.caption(
    "Portfólio profissional | Rogério Sá de Macedo | "
    "Engenharia de Inteligência Artificial"
)
