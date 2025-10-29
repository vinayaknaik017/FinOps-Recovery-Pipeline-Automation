variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "cluster_name" {
  type    = string
  default = "discoverdollar-eks"
}

variable "vpc_id" {
  description = "VPC id for EKS"
  type        = string
  default     = ""
}

variable "subnet_ids" {
  description = "List of subnet ids"
  type        = list(string)
  default     = []
}

variable "db_username" {
  type = string
  default = "dbadmin"
}
variable "db_password" {
  type = string
  default = "change_me"
}
