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