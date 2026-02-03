from dotenv import load_dotenv
import os

load_dotenv()

mongodb_uri = os.getenv("MONGODB_URI")
rabbitmq_uri = os.getenv("RABBITMQ_URI")
secret_key = os.getenv("SECRET_KEY")


print(mongodb_uri,rabbitmq_uri,secret_key)