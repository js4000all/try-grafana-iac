/*
resource "grafana_folder" "monitoring_systems" {
  title = "Monitoring Systems"
}
*/

resource "grafana_folder" "application_monitoring" {
  title = "Application Monitoring"
}

resource "grafana_organization" "sample_site" {
  provider = grafana.admin
  name     = "Sample Site"
}
