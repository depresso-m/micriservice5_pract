import pika

def callback(ch, method, properties, body):
    print(f"[Consumer2] Received: {body.decode()}")
    ch.basic_ack(delivery_tag=method.delivery_tag)

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

queue_name = 'queue2'

exchange_name = 'direct_exchange'
channel.exchange_declare(exchange=exchange_name, exchange_type='direct', durable=False)

channel.queue_declare(queue=queue_name, durable=False)

channel.queue_bind(exchange='direct_exchange', queue=queue_name, routing_key='service2')

channel.basic_consume(queue=queue_name, on_message_callback=callback)

print("[*] Consumer2 в ожидании сообщений. Для выхода нажмите CTRL+C")
channel.start_consuming()
