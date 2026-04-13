from pika import ConnectionParameters, BlockingConnection
from config import connection_params


def callback_process_message(ch, method, properties, body):
    print(f"Received message: {body.decode()}")

    ch.basic_ack(delivery_tag=method.delivery_tag) # a confirmation that we have acknowledged current message

def main():
    with BlockingConnection(connection_params) as connection:
        with connection.channel() as channel:
            channel.queue_declare(queue='messages')
            channel.basic_consume(
                queue='messages',
                on_message_callback=callback_process_message, #the function that is called when some specific message is received.
                # Some received arguments are put inside it

            )
            print("Waiting for messages...")
            channel.start_consuming() #constant consuming --> makes sure that the script does not end



if __name__ == '__main__':
    main()
