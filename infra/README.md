# Cosmos DB NoSQL Infrastructure

This Terraform configuration provisions an Azure Cosmos DB for NoSQL account, database, and container in the West Europe region.

## Prerequisites

- [Terraform](https://www.terraform.io/downloads.html) installed (v1.0+)
- [Azure CLI](https://docs.microsoft.com/en-us/cli/azure/install-azure-cli) installed and authenticated (`az login`)

## Resources Created

- **Resource Group**: `rg-cosmos-westeurope` (default)
- **Cosmos DB Account**: `cosmos-nosql-account-westeurope` (default)
- **SQL Database**: `cosmos-sql-db` (default)
- **SQL Container**: `cosmos-sql-container` (default)

## Usage

1.  **Initialize Terraform:**

    ```bash
    terraform init
    ```

2.  **Plan the deployment:**

    ```bash
    terraform plan
    ```

3.  **Apply the configuration:**

    ```bash
    terraform apply
    ```

## Variables

You can customize the deployment by overriding the default variables in `variables.tf` or by creating a `terraform.tfvars` file.

| Variable Name | Description | Default |
| :--- | :--- | :--- |
| `location` | Azure region | `West Europe` |
| `resource_group_name` | Name of the resource group | `rg-cosmos-westeurope` |
| `cosmos_account_name` | Name of the Cosmos DB account | `cosmos-nosql-account-westeurope` |
| `cosmos_database_name` | Name of the SQL database | `cosmos-sql-db` |
| `cosmos_container_name` | Name of the SQL container | `cosmos-sql-container` |
| `partition_key_path` | Partition key path for the container | `/id` |

## Outputs

After a successful apply, Terraform will output:

- `cosmos_db_endpoint`: The endpoint of the Cosmos DB account.
- `cosmos_db_primary_key`: The primary master key (sensitive).
- `cosmos_db_connection_strings`: Connection strings (sensitive).

## Partitioning Concepts

In Cosmos DB, partitioning is how the system scales to handle massive amounts of data and throughput.

### 1. Logical Partition (Your View)
A **Logical Partition** is a bucket of items that all share the same **Partition Key** value.
*   **Defined by:** The `partition_key_path` variable (default: `/id`).
*   **Concept:** Think of it as a "folder" for your data. All items with the same partition key value reside in the same logical partition.
*   **Limit:** A single logical partition cannot exceed **20 GB** of data.
*   **Best Practice:** Use a partition key with a wide range of values (high cardinality) to spread data and requests evenly.

### 2. Physical Partition (Azure's View)
A **Physical Partition** is the actual underlying hardware (SSD storage and compute resources) that stores your data.
*   **Managed by:** Azure automatically. You cannot create or destroy these directly.
*   **Relationship:** One physical partition can hold **one or more** logical partitions. As data grows or throughput needs increase, Cosmos DB automatically splits physical partitions and moves logical partitions to new ones.
*   **Limits:** A single physical partition can hold up to **50 GB** of data and support up to **10,000 RU/s**.

### The Relationship
Imagine a **Hotel** (The Container):
*   **Logical Partition**: A **Room**. Defined by the Room Number (Partition Key). All items for that key go in that room.
*   **Physical Partition**: A **Floor** or **Wing** of the hotel. One floor (Physical Partition) contains many rooms (Logical Partitions). If a floor gets too full, the hotel builds a new wing (splits the partition) and moves some rooms there.

### Current Configuration Note
Since `partition_key_path` defaults to `/id`, and `id` is typically unique per item:
*   **Every item will be in its own Logical Partition.**
*   **Pros:** Perfect distribution of data; no "hot partitions". Excellent for point reads (Key-Value lookups).
*   **Cons:** Queries that need to aggregate data across multiple items (cross-partition queries) may be more expensive if not filtered by partition key.
