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
