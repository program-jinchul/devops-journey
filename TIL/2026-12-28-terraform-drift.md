TIL (2026-12-28): Terraform reverts manual changes that are not in the code

I opened port 443 with the AWS CLI, but I didn't update the Terraform code.
The next `terraform apply` removed port 443 because Terraform treats the code as the source of truth.
I added port 443 to the code and applied it. After that, `terraform plan` showed "No changes".

Lesson: If you fix something manually in an emergency, update the code before the next `terraform apply`.