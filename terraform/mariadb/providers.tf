terraform {
  required_providers {
    mysql = {
      source  = "petoju/mysql"
      version = "~> 3.0"
    }
  }
}

provider "mysql" {
  endpoint = "mariadb:3306"
  username = var.mariadb_admin_username
  password = var.mariadb_admin_password
}
