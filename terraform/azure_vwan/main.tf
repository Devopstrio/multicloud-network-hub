# Azure Virtual WAN & Virtual Hub Network Connectivity Module
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }
}

provider "azurerm" {
  features {}
}

resource "azurerm_resource_group" "vwan_rg" {
  name     = "rg-devopstrio-vwan-hub"
  location = var.location

  tags = {
    Env = var.environment
  }
}

resource "azurerm_virtual_wan" "network_vwan" {
  name                = "vwan-devopstrio-prod"
  resource_group_name = azurerm_resource_group.vwan_rg.name
  location            = azurerm_resource_group.vwan_rg.location
}
