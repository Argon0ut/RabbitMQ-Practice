from pika import ConnectionParameters
from dotenv import load_dotenv
import os

load_dotenv()

connection_params = ConnectionParameters(
    host=os.getenv('RBTMQ_HOST'),
    port=int(os.getenv('RBTMQ_PORT'))
)