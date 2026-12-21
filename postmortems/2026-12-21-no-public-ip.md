Symptom: Could not reach the running EC2 instance because it had no public IP address.
Cause: The instance had no public IP because the subnet did not set map_public_ip_on_launch, which defaults to false.
Fix: Set map_public_ip_on_launch to true on the public subnet. Also added a key pair, user_data to install Nginx, and root outputs.
Prevention: The public_ip output now makes a missing IP visible right after apply, and a diagnostic CLI will check for a public IP as its first step.