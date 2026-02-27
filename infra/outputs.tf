output "cosmos_db_endpoint" {
  value = azurerm_cosmosdb_account.acc.endpoint
}

output "cosmos_db_primary_key" {
  value     = azurerm_cosmosdb_account.acc.primary_key
  sensitive = true
}

output "cosmos_db_connection_strings" {
  value     = azurerm_cosmosdb_account.acc.connection_strings
  sensitive = true
}
