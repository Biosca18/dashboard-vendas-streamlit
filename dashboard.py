
import streamlit as st
import pandas as pd

# 1. Configuração inicial da página
st.set_page_config(page_title="Dashboard EcoCup", layout="wide")

st.title("Dashboard de Vendas Interativo - EcoCup")
st.markdown("Este dashboard apresenta uma visão geral das vendas da EcoCup, permitindo a análise de dados de forma interativa.")

# 2. Carregando os dados (usando cache para o site ficar ultra rápido)
@st.cache_data
def carregar_dados():
    # Simulando nossa base já limpa e com lucro calculado
    dados = {
        'Regiao': ['Sul', 'Sul', 'Norte', 'Nordeste', 'Norte', 'Sudeste', 'Sul', 'Nordeste', 'Sudeste', 'Sul'],
        'Produto': ['Copo Bambu', 'Canudo Inox', 'Ecobag', 'Copo Bambu', 'Filtro', 'Canudo Inox', 'Ecobag', 'Filtro', 'Copo Bambu', 'Filtro'],
        'Faturamento': [150, 50, 120, 200, 90, 80, 110, 160, 150, 90],
        'Lucro': [50, 20, 40, 70, 30, 25, 35, 60, 45, 30]
    }
    return pd.DataFrame(dados)
df = carregar_dados()

# --- 3. A BARRA LATERAL (Filtros interativos) ---
st.sidebar.header("Filtros de Análise")
regioes_unicas = df['Regiao'].unique().tolist()

# Cria uma caixa de seleção múltipla. O usuário escolhe o que quer ver.
regiao_selecionada = st.sidebar.multiselect(
    "Selecione a(s) Região(ões):",
    options=regioes_unicas,
    default=regioes_unicas  # Por padrão, todas as regiões estão selecionadas
)

# A mágica acontece aqui: O Pandas filtra a tabela baseado no que o usuário clicou!
df_filtrado = df[df['Regiao'].isin(regiao_selecionada)]

# --- 4. A ÁREA PRINCIPAL (Visuais) ---
# Dividindo a tela em duas colunas
col1, col2 = st.columns(2)

with col1:
    st.subheader("Tabela de Dados Filtrada")
    st.dataframe(df_filtrado, use_container_width=True) # Mostra a tabela interativa

with col2:
    st.subheader("Gráfico de Faturamento por Região")
    # Agrupa os dados filtrados e desenha o gráfico nativo do Streamlit
    lucro_regiao = df_filtrado.groupby('Regiao')['Lucro'].sum().reset_index()

    st.bar_chart(data=lucro_regiao, x='Regiao', y='Lucro', color="#1f77b4")

st.success("Análise atualizada com sucesso! ✅")