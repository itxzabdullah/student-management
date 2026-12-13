terraform {
    required_providers {
        docker = {
            source = "kreuzwerker/docker"
            version = "~> 4.7.0"
        }
    }
}

provider "docker" {}

resource "docker_network" "app_network" {
    name = var.network_name
}

resource "docker_volume" "app_data" {
    name = "student_mgmt_tf_vol"
}

resource "docker_container" "student_app" {
    name = "student-mgmt-terraform"
    image = var.app_image_name

    ports{
        internal = 8000
        external = var.external_port
    }

    volumes {
        volume_name = docker_volume.app_data.name
        container_path = "/app/data"
    }

    networks_advanced{
        name = docker_network.app_network.name
    }
}