#!/bin/bash

CONTAINER_NAME="mqtt-broker"
PUBLISHER_SCRIPT="publisher_temperatura.py"
SUBSCRIBER_SCRIPT="subscriber_temperatura.py"
DASHBOARD_SCRIPT="dashboard.py"
VENV_PATH="venv/bin/activate"

echo "Verificando o status do broker MQTT ($CONTAINER_NAME)..."

if [ "$(docker ps -q -f name=$CONTAINER_NAME)" ]; then
    echo "Broker MQTT já está rodando."
else
    echo "Broker MQTT não está rodando. Iniciando via docker-compose..."
    docker-compose up -d
    
    sleep 3 
    echo "✅ Broker iniciado."
fi

echo "------------------------------------------"


echo "Ativando o ambiente virtual..."
if [ -f "$VENV_PATH" ]; then
    source "$VENV_PATH"
    echo "✅ Ambiente virtual ativado."
else
    echo "❌ Erro: Ambiente virtual não encontrado em $VENV_PATH."
    echo "Certifique-se de que o venv foi criado na mesma pasta do script."
    exit 1
fi

echo "Iniciando o Subscriber..."
python3 $SUBSCRIBER_SCRIPT &
SUB_PID=$!

echo "Iniciando o Publisher..."
python3 $PUBLISHER_SCRIPT &
PUB_PID=$!

cleanup() {
    echo ""
    echo "Encerrando os processos..."
    echo "Matando Publisher (PID: $PUB_PID) e Subscriber (PID: $SUB_PID)..."
    kill $PUB_PID $SUB_PID 2>/dev/null
    echo "Encerrado com sucesso."
    exit 0
}

# Associa a função cleanup ao sinal SIGINT (Ctrl+C)
trap cleanup SIGINT

echo "------------------------------------------"

echo "📊 Iniciando o Dashboard Streamlit..."
streamlit run $DASHBOARD_SCRIPT
