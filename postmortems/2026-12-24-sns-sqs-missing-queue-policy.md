Postmortem (2026-12-24): SNS messages not delivered to SQS queues

Symptom: Messages published to the SNS topic did not arrive in the subscribed SQS queues.
Cause: The queues had no access policy that allowed the SNS topic to send messages. Unlike the console, the CLI does not add this policy automatically.
Action: Added an access policy to each queue, published a message again, and verified that both queues received it.
Prevention: When creating an SNS-to-SQS subscription with the CLI or Terraform, define the queue access policy together with the subscription.