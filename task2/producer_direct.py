import pika
import time
import random

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

exchange_name = 'direct_exchange'
channel.exchange_declare(exchange=exchange_name, exchange_type='direct')

# Список routing keys
routing_keys = ['service1', 'service2']

for i in range(20):  # отправляем 20 сообщений
    rk = random.choice(routing_keys)
    sleep_time = '*' * random.randint(1, 5)
    message = f"Task {i} {sleep_time}"
    channel.basic_publish(
        exchange=exchange_name,
        routing_key=rk,
        body=message
    )
    print(f"[x] Отправлено: {message} в {rk}")
    time.sleep(0.5)

connection.close()
