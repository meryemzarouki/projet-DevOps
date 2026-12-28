# Configuration Terraform
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# Connexion au fournisseur AWS
provider "aws" {
  region  = var.aws_region
  profile = "terraform"
}

# Recherche de l'image Ubuntu 24.04
data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-noble-24.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }

  filter {
    name   = "architecture"
    values = ["x86_64"]
  }
}

# Importation de la clé publique SSH
resource "aws_key_pair" "devops" {
  key_name   = "devops-project-key"
  public_key = file(pathexpand("~/.ssh/devops-key.pub"))
}

# Configuration du groupe de sécurité
resource "aws_security_group" "devops_sg" {
  name        = "devops-project-sg"
  description = "Autoriser SSH et communication interne"
  vpc_id      = var.vpc_id

  # Acces SSH
  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"

    cidr_blocks = concat([var.my_ip_cidr], var.ssh_allowed_cidrs)
  }

  # Communication interne Master-Worker
  ingress {
    description = "Communication interne Master-Worker"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    self        = true
  }

  # API Kubernetes
  ingress {
    description = "API Kubernetes"
    from_port   = 6443
    to_port     = 6443
    protocol    = "tcp"

    cidr_blocks = concat([var.my_ip_cidr], var.kubernetes_allowed_cidrs)
  }

  # NodePort Kubernetes
  ingress {
    description = "NodePort"
    from_port   = 30000
    to_port     = 32767
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Connexions sortantes
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "devops-project-sg"
  }
}

# Création des deux machines virtuelles EC2
resource "aws_instance" "nodes" {
  count = 2

  ami           = data.aws_ami.ubuntu.id
  instance_type = var.instance_type

  subnet_id = var.subnet_id

  vpc_security_group_ids = [
    aws_security_group.devops_sg.id
  ]

  key_name                    = aws_key_pair.devops.key_name
  associate_public_ip_address = true

  tags = {
    Name = count.index == 0 ? "devops-master" : "devops-worker"
    Role = count.index == 0 ? "Master" : "Worker"
  }

  root_block_device {
    volume_size = 15
  }
}
