output "container_id" {
    description = "ID of the provisioned Docker container"
    value  = docker_container.student_app.id
}

output "application_url" {
    description = "URL to access provisioned application"
    value  = "http://localhost:${var.external_port}"
}