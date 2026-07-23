terraform {
  required_providers {
    grafana = {
      source  = "grafana/grafana"
      version = "~> 3.0" # Use the version matching your target workspace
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
