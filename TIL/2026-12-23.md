TIL (2026-12-23): ALB + ASG self-healing

I stopped Nginx on an EC2 instance behind an ALB, while the instance itself kept running.
Within about 20 seconds, the ALB marked it as unhealthy and stopped sending traffic to it, so only the instance in the other AZ responded.
A few minutes later, the Auto Scaling Group terminated the instance and replaced it with a new one.
The service stayed up the whole time because the other AZ kept serving requests.

Lesson: The ALB removes a failed target from traffic, but only the ASG creates a replacement. You need both for self-healing.