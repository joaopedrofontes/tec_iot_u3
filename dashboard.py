import streamlit as st
import pandas as pd
import os
from datetime import datetime

CSV_FILE = "dados_temperatura.csv"


st.set_page_config(page_title="Dashboard IoT", page_icon="🌡️", layout="wide")

st.title("🌡️ Monitoramento de Temperatura e Latência")

@st.fragment(run_every=2)
def atualizar_dashboard():
    if os.path.exists(CSV_FILE):
        try:
            df = pd.read_csv(CSV_FILE)
            
            if not df.empty:

                df['temperatura'] = pd.to_numeric(df['temperatura'])
                df['momento_saida'] = pd.to_numeric(df['momento_saida'])
                df['momento_chegada'] = pd.to_numeric(df['momento_chegada'])
                

                df['latencia_ms'] = (df['momento_chegada'] - df['momento_saida']) * 1000
                

                df['horario'] = df['momento_chegada'].apply(
                    lambda x: datetime.fromtimestamp(x).strftime('%H:%M:%S')
                )
                
                ultima_leitura = df.iloc[-1]
                temp_atual = ultima_leitura['temperatura']
                latencia_atual = ultima_leitura['latencia_ms']
                horario_atual = ultima_leitura['horario']
                

                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(label=f"Última Temperatura ({horario_atual})", value=f"{temp_atual} °C")
                with col2:
                    st.metric(label="Latência Atual", value=f"{latencia_atual:.2f} ms")
                
              
                df_plot = df.tail(30).set_index('horario')
                
               
                st.subheader("Histórico de Temperatura")
                st.line_chart(df_plot['temperatura'], height=350)
                
                st.divider() 
                
                st.subheader("Histórico de Latência (ms)")
                st.line_chart(df_plot['latencia_ms'], height=350, color="#ff4b4b")
                
            else:
                st.info("Aguardando primeiras leituras do MQTT...")
                
        except Exception as e:
            st.warning("Atualizando dados...")
    else:
        st.info("O arquivo CSV ainda não foi criado. Inicie o subscriber para começar.")
        
atualizar_dashboard()