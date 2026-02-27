import os
import uuid
from azure.cosmos import CosmosClient, PartitionKey
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

ENDPOINT = os.environ.get("COSMOS_ENDPOINT")
KEY = os.environ.get("COSMOS_KEY")
DATABASE_NAME = os.environ.get("COSMOS_DATABASE_NAME", "cosmos-sql-db")
CONTAINER_NAME = os.environ.get("COSMOS_CONTAINER_NAME", "cosmos-sql-container")

if not ENDPOINT or not KEY:
    print("Error: Please set COSMOS_ENDPOINT and COSMOS_KEY environment variables.")
    exit(1)

def write_data():
    client = CosmosClient(ENDPOINT, credential=KEY)
    database = client.get_database_client(DATABASE_NAME)
    container = database.get_container_client(CONTAINER_NAME)

    # Create a sample item
    item_id = str(uuid.uuid4())
    item = {
        "id": item_id,
        "name": "Sample Item",
        "description": "This is a sample item created by the write_data.py script.",
        "category": "sample",
        "isActive": True
    }

    try:
        container.upsert_item(item)
        print(f"Successfully upserted item with id: {item_id}")
        print(f"Item content: {item}")
    except Exception as e:
        print(f"Error writing data: {e}")

if __name__ == "__main__":
    write_data()
