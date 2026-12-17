
## Ejercicio 1

![Ejercicio 1](capturas/Ej1.png)
![Ejercicio 1 Funciona](capturas/Ej1Funciona.png)

## Ejercicio 2

![Ejercicio 2](capturas/Ej2.png)
![Ejercicio 2 Funciona](capturas/Ej2Funciona.png)

## Ejercicio 3

![Ejercicio 3](capturas/Ej3.png)
![Ejercicio 3 Funciona](capturas/Ej3Funciona.png)

## Ejercicio 4

![Ejercicio 4](capturas/Ej4.png)
![Ejercicio 4 Funciona](capturas/Ej4Funciona.png)


## Ejercicio 5

```python
import json
import os

import boto3
from dotenv import load_dotenv

load_dotenv()

REGION = "us-east-1"
QUEUE_NAME = "MiBuzon"

sqs = boto3.client("sqs", region_name=REGION)
queue_url = sqs.get_queue_url(QueueName=QUEUE_NAME)["QueueUrl"]

mensajes = [
    {"prioridad": "ALTA", "mensaje": "Servidor caído"},
    {"prioridad": "BAJA", "mensaje": "Informe semanal"},
]

for datos in mensajes:
    response = sqs.send_message(
        QueueUrl=queue_url,
        MessageBody=json.dumps(datos),
    )
    print(f"Enviado {datos} -> MessageId: {response['MessageId']}")
```

![Ejercicio 5](capturas/Ej5.png)
![Ejercicio 5 Funciona](capturas/Ej5Funciona.png)
![Ejercicio 5 Funciona](capturas/Ej5Funciona2.png)

## Ejercicio 6

![Ejercicio 6](capturas/Ej6.png)

### Habría que editar el 13:27 a 8:40, ya que ese solo lo puse de prueba.
![Ejercicio 6 Event](capturas/Ej6Event.png)
![Ejercicio 6 Funciona](capturas/Ej6Funciona.png)

## Ejercicio 7

![Ejercicio 7](capturas/Ej7.png)
![Ejercicio 7 Event](capturas/Ej7Event.png)
![Ejercicio 7 Funciona](capturas/Ej7Funciona.png)

## Ejercicio 8

![Ejercicio 8](capturas/Ej8.png)
![Ejercicio 8 Funciona](capturas/Ej8Funciona.png)