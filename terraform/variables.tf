variable "grafana_url" {
  description = "Grafana instance URL"
  type        = string
}

variable "grafana_token" {
  description = "Grafana service account token"
  type        = string
  sensitive   = true
}

variable "grafana_admin_user" {
  description = "Grafana server administrator username"
  type        = string
  default     = "admin"
}

variable "grafana_admin_password" {
  description = "Grafana server administrator password"
  type        = string
  sensitive   = true
}

variable "mariadb_admin_username" {
  type = string
}
variable "mariadb_admin_password" {
  type      = string
  sensitive = true
}

variable "app_writer_password" {
  type      = string
  sensitive = true
}

variable "report_reader_password" {
  type      = string
  sensitive = true
}
