from pika import ConnectionParameters, BlockingConnection
from config import connection_params

def main():
    with BlockingConnection(connection_params) as connection: # 1 --> connection
        with connection.channel() as channel: # 2 --> channel
            channel.queue_declare(queue="messages")
            channel.basic_publish(
                exchange="",
                routing_key="messages",
                body="RabbitMQ..."
            )
            print("Message sent!")


if __name__ == '__main__':
    main()