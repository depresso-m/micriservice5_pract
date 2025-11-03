import pika

QUEUE_NAME = 'ikbo-11_cherepov'

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost', port=5672)
)
channel = connection.channel()

channel.queue_declare(queue=QUEUE_NAME, durable=True)

message = 'Сообщение, сохраняемое при перезапуске брокера'
channel.basic_publish(
    exchange='',
    routing_key=QUEUE_NAME,
    body=message,
    properties=pika.BasicProperties(
        delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE
    )
)

print(f"[x] Отправлено: {message}")
connection.close()