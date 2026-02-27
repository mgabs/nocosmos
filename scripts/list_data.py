import os
from azure.cosmos import CosmosClient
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

def list_all_data():
    client = CosmosClient(ENDPOINT, credential=KEY)
    database = client.get_database_client(DATABASE_NAME)
    container = database.get_container_client(CONTAINER_NAME)

    # Query to select all items
    query = "SELECT * FROM c"

    print("Listing all items in the container...")
    try:
        items = list(container.query_items(
            query=query,
            enable_cross_partition_query=True
        ))
        
        print(f"Total items found: {len(items)}")
        for item in items:
            print(f"--------------------------------------------------")
            print(f"ID: {item.get('id')}")
            print(f"Content: {item}")
            
    except Exception as e:
        print(f"Error listing data: {e}")

if __name__ == "__main__":
    list_all_data()
