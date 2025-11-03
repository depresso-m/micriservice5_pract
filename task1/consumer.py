import pika
import random


QUEUE_NAME = 'ikbo-11_cherepov'

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost', port=5672)
)
channel = connection.channel()

channel.queue_declare(queue=QUEUE_NAME, durable=True)

def callback(ch, method, properties, body):
    print(f"[x] Получено сообщение: {body.decode()}")
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback)

run_id = random.randint(1000, 9999)
print(f" [*] Ожидание сообщений (запуск #{run_id}). Для выхода нажмите CTRL+C")
channel.start_consuming()
