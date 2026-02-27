variable "location" {
  type        = string
  description = "The Azure region where resources will be created"
  default     = "West Europe"
}

variable "resource_group_name" {
  type        = string
  description = "The name of the resource group"
  default     = "rg-cosmos-westeurope"
}

variable "cosmos_account_name" {
  type        = string
  description = "The name of the Cosmos DB account"
  default     = "cosmos-nosql-account-westeurope"
}

variable "cosmos_database_name" {
  type        = string
  description = "The name of the Cosmos DB SQL database"
  default     = "cosmos-sql-db"
}

variable "cosmos_container_name" {
  type        = string
  description = "The name of the Cosmos DB SQL container"
  default     = "cosmos-sql-container"
}

variable "partition_key_path" {
  type        = string
  description = "The partition key path for the container"
  default     = "/id"
}
