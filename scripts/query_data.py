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

def query_data():
    client = CosmosClient(ENDPOINT, credential=KEY)
    database = client.get_database_client(DATABASE_NAME)
    container = database.get_container_client(CONTAINER_NAME)

    # Example query: Find all items where category is 'sample'
    query = "SELECT * FROM c WHERE c.category = @category"
    parameters = [
        {"name": "@category", "value": "sample"}
    ]

    print(f"Running query: {query}")
    try:
        items = list(container.query_items(
            query=query,
            parameters=parameters,
            enable_cross_partition_query=True
        ))
        
        print(f"Found {len(items)} items:")
        for item in items:
            print(f"- ID: {item.get('id')}, Name: {item.get('name')}")
            
    except Exception as e:
        print(f"Error querying data: {e}")

if __name__ == "__main__":
    query_data()
