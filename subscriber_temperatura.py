import paho.mqtt.client as mqtt
import csv
import time
import os

broker = "localhost"
topico = "temperatura"
CSV_FILE = "dados_temperatura.csv"

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["momento_saida", "momento_chegada", "temperatura"])

def on_message(client, userdata, message):
    
    momento_chegada = time.time() 
    payload = message.payload.decode()
    
    try:
        temperatura, momento_saida = payload.split("|")
        
        print(f"Recebido: {temperatura} °C | Saída: {momento_saida} | Chegada: {momento_chegada:.4f}")
        
        with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([momento_saida, momento_chegada, temperatura])
            
    except ValueError:
        print("Ignorando mensagem fora do padrão esperado...")

client = mqtt.Client()
client.connect(broker)
client.subscribe(topico)
client.on_message = on_message

print("Escutando o tópico e salvando latência no CSV...")
client.loop_forever()