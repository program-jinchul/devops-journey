Postmortem (2026-12-28): Port 443 was closed again after terraform apply

Symptom: After `terraform apply`, port 443 was closed again.
Cause: The port 443 rule was added manually and was not in the code, so Terraform removed it.
Fix: I added the port 443 rule to the code and ran `terraform apply`. After that, `terraform plan` showed "No changes".
Prevention: Update the code right after a manual fix, and check the plan for unexpected changes before running `terraform apply`.