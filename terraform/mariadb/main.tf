resource "mysql_database" "sample_app" {
  name                  = "sample_app"
  default_character_set = "utf8mb4"
  default_collation     = "utf8mb4_unicode_ci"

  lifecycle {
    prevent_destroy = true
  }
}

resource "mysql_user" "app_writer" {
  user               = "app_writer"
  host               = "%"
  plaintext_password = var.app_writer_password
}

resource "mysql_user" "report_reader" {
  user               = "report_reader"
  host               = "%"
  plaintext_password = var.report_reader_password
}

resource "mysql_grant" "app_writer" {
  user     = mysql_user.app_writer.user
  host     = mysql_user.app_writer.host
  database = mysql_database.sample_app.name

  privileges = [
    "SELECT",
    "INSERT",
    "UPDATE",
    "DELETE",
  ]
}

resource "mysql_grant" "report_reader" {
  user     = mysql_user.report_reader.user
  host     = mysql_user.report_reader.host
  database = mysql_database.sample_app.name
  privileges = [
    "SELECT"
  ]
}
