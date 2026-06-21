import paho.mqtt.client as mqtt
import random
import time

BROKER = "localhost"
PORT = 1883
TOPIC = "temperatura"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

print("Iniciando envio de mensagens com timestamp...")

while True:
    temperatura = round(random.uniform(18.0, 40.0), 2)
    momento_saida = time.time()
    
    # Formato do payload: "26.15|1719000000.1234"
    payload = f"{temperatura}|{momento_saida}"
    
    client.publish(TOPIC, payload)
    print(f"Enviado: {temperatura} °C no instante {momento_saida:.4f}")
    
    time.sleep(1)