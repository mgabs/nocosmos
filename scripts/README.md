# Cosmos DB Scripts

This directory contains Python scripts to interact with the Azure Cosmos DB NoSQL container created by the Terraform infrastructure.

## Prerequisites

1.  **Python 3.6+** installed.
2.  **Install dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

3.  **Set Environment Variables**:

    You need to provide the Cosmos DB Endpoint and Key. You can get these from the Terraform outputs (`terraform output` in the `infra` directory).

    Create a `.env` file in this directory or export them in your shell:

    ```bash
    export COSMOS_ENDPOINT="<your-cosmos-db-endpoint>"
    export COSMOS_KEY="<your-cosmos-db-primary-key>"
    
    # Optional overrides if you changed defaults
    # export COSMOS_DATABASE_NAME="cosmos-sql-db"
    # export COSMOS_CONTAINER_NAME="cosmos-sql-container"
    ```

## Scripts

### 1. Write Data (`write_data.py`)

Inserts a sample item into the container.

```bash
python write_data.py
```

### 2. Query Data (`query_data.py`)

Runs a specific query (filtering by category 'sample') and prints the results.

```bash
python query_data.py
```

### 3. List Data (`list_data.py`)

Retrieves and lists all items in the container.

```bash
python list_data.py
```
