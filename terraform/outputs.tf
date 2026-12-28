output "master_public_ip" {
  description = "Adresse IP publique du Master"
  value       = aws_instance.nodes[0].public_ip
}

output "worker_public_ip" {
  description = "Adresse IP publique du Worker"
  value       = aws_instance.nodes[1].public_ip
}

output "master_private_ip" {
  description = "Adresse IP privee du Master"
  value       = aws_instance.nodes[0].private_ip
}

output "worker_private_ip" {
  description = "Adresse IP privee du Worker"
  value       = aws_instance.nodes[1].private_ip
}
