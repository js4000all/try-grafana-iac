terraform {
  required_providers {
    grafana = {
      source  = "grafana/grafana"
      version = "~> 3.0" # Use the version matching your target workspace
    }
    mysql = {
      source  = "petoju/mysql"
      version = "~> 3.0"
    }
  }
}

provider "grafana" {
  url  = var.grafana_url
  auth = var.grafana_token
}

provider "grafana" {
  alias = "admin"

  url  = var.grafana_url
  auth = "${var.grafana_admin_user}:${var.grafana_admin_password}"
}

provider "mysql" {
  endpoint = "mariadb:3306"
  username = var.mariadb_admin_username
  password = var.mariadb_admin_password
}
