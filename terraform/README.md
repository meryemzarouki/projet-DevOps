# Infrastructure Cloud AWS - Terraform

## Objectif

Provisionner une infrastructure Cloud AWS pour le projet DevOps
de deploiement d'une application Flask REST API.

## Infrastructure

- Fournisseur Cloud : AWS
- Region : eu-north-1 (Stockholm)
- Deux instances EC2 de type t3.micro
- Systeme : Ubuntu 24.04 LTS
- Un Master et un Worker pour Kubernetes (K3s)
- Stockage EBS : 15 GiB par instance
- Authentification SSH par cle publique

## Configuration reseau

| Port | Protocole | Utilisation |
|------|-----------|-------------|
| 22 | TCP | SSH, adresses autorisees |
| 6443 | TCP | API Kubernetes, adresses autorisees |
| 30000-32767 | TCP | Services Kubernetes NodePort |
| Tous | Tous | Communication interne Master-Worker |

Les connexions sortantes IPv4 sont autorisees.
La plage NodePort est exposee publiquement pour le projet de demonstration.

## Fichiers

- main.tf : definition de l'infrastructure
- variables.tf : variables de configuration
- outputs.tf : adresses IP des instances
- terraform.tfvars.example : exemple de configuration
- .terraform.lock.hcl : verrouillage des dependances
- .gitignore : exclusion des fichiers sensibles

## Prerequis

- Terraform
- AWS CLI avec un profil nomme terraform
- Un VPC et un sous-reseau AWS existants
- Une cle publique SSH ~/.ssh/devops-key.pub

## Validation

terraform init
terraform fmt
terraform validate

## Securite

Les fichiers d'etat, les identifiants AWS, les cles SSH
et les fichiers tfvars reels ne sont pas publies.

Ne pas executer terraform apply depuis cette copie GitHub
pour administrer l'infrastructure existante.

L'etat Terraform original est conserve par le responsable Cloud.
