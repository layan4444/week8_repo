import pandas as pd
import random
from datetime import datetime, timedelta

 

logs = []

 

for i in range(500):

    log = {

        "timestamp": datetime.now() - timedelta(minutes=random.randint(0, 1000)),

        "source_ip": f"192.168.1.{random.randint(1,255)}",

        "destination_ip": f"10.0.0.{random.randint(1,255)}",

        "port": random.choice([80, 443, 22, 21, 4444, 5555]),

        "bytes_sent": random.randint(100, 10000),

        "bytes_received": random.randint(100, 10000),

        "failed_logins": random.randint(0, 20),

        "request_count": random.randint(1, 100)

    }

 

    logs.append(log)

 

df = pd.DataFrame(logs)

df.to_csv("logs.csv", index=False)

 

print("Logs generated!")