# Définition des versions et des providers
terraform {
  required_version = "~> 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

# Instanciation du provider AWS à Paris
provider "aws" {
  region  = "eu-west-3"
  profile = "esgi"

  default_tags {
    tags = {
      school    = "esgi"
      promotion = "al-m2"
      user      = local.user_name
    }
  }
}