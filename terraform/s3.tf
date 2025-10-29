resource "random_id" "suffix" { byte_length = 4 }

resource "aws_s3_bucket" "models" {
  bucket = "discoverdollar-models-${random_id.suffix.hex}"
  acl    = "private"
  tags = {
    Name = "discoverdollar-models"
    Env  = "dev"
  }
}
