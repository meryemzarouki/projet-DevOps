
variable "aws_region" {
  description = "Region AWS"
  type        = string
  default     = "eu-north-1"
}

variable "vpc_id" {
  description = "ID du VPC existant"
  type        = string
}

variable "subnet_id" {
  description = "ID du sous-reseau"
  type        = string
}

variable "instance_type" {
  description = "Type des instances EC2"
  type        = string
  default     = "t3.micro"
}

variable "my_ip_cidr" {
  description = "Adresse IP publique autorisee pour SSH"
  type        = string
}

variable "ssh_allowed_cidrs" {
  description = "Adresses CIDR des membres autorises pour SSH"
  type        = list(string)
}

variable "kubernetes_allowed_cidrs" {
  description = "Adresses CIDR autorisees pour API Kubernetes"
  type        = list(string)
}
