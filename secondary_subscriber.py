import paho.mqtt.client as mqtt
import time

BROKER = "localhost"
PORT = 1883
TOPIC = "temperatura"
NUM_LISTENERS = 10  


def on_message(client, userdata, message):
    momento_chegada = time.time()
    payload = message.payload.decode()
    
    listener_id = userdata['id']
    
    try:
        temperatura, momento_saida = payload.split("|")
        #latencia = (momento_chegada - float(momento_saida)) * 1000

        print(f"[Listener {listener_id:02d}] {temperatura}")
        
    except ValueError:
        pass

print(f"Iniciando {NUM_LISTENERS} listeners em paralelo para teste...")

clientes = []

for i in range(1, NUM_LISTENERS + 1):

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, userdata={'id': i})
    client.on_message = on_message
    
    client.connect(BROKER, PORT, 60)
    client.subscribe(TOPIC)
    
    client.loop_start()
    clientes.append(client)

try:
    while True:
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\nEncerrando listeners")
    for c in clientes:
        c.loop_stop()
        c.disconnect()
    print("Teste finalizado")