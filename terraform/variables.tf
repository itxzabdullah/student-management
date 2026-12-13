variable "app_image_name" {
    description = "Docker image tag for the Student Management app"
    type = string
    default = "student-mgmt:1.0"
}

variable "external_port" {
    description = "Host port exposed for the application"
    type = number
    default = "8085"
}

variable "network_name" {
    description = "Custom Docker bridge network name"
    type = string
    default = "student_mgmt_tf_net"
}