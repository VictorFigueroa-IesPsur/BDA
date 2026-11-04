import time
import random
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

URL = "http://localhost:8086"
TOKEN = "rargKbWEZmdCz-O1PEYr5IEQGNrJrD0g9VR-iVtT2y69gMk1AEqC3Te6UM1pR1H0Vpmvvh3Tm9xc5GTZbg4EZw=="
ORG = "IABD"
BUCKET = "sensores"

with InfluxDBClient(url=URL, token=TOKEN, org=ORG) as client:
    write_api = client.write_api(write_options=SYNCHRONOUS)
    print("Enviando telemetría continua a InfluxDB... (Ctrl+C para detener)")
    
    devices = ["router_01", "router_02", "sensor_fabrica_A"]
    
    while True:
        for dev in devices:
            temp = round(random.uniform(20.0, 35.0), 2)
            lat = round(random.uniform(5.0, 45.0), 2)
            
            p = (Point("telemetria")
                 .tag("dispositivo", dev)
                 .field("temperatura", temp)
                 .field("latencia", lat))
            
            write_api.write(bucket=BUCKET, org=ORG, record=p)
            print(f"[{dev}] Ingestado -> Temp: {temp} °C | Latencia: {lat} ms")
            
        time.sleep(2)