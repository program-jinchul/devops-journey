TIL (2026-12-24): SNS to SQS fan-out needs a queue access policy

I subscribed two SQS queues to an SNS topic and published a message, but the queues received nothing.
The two SQS queues didn't have a queue access policy, so the SNS topic couldn't send messages to them.
I added a queue access policy to each queue that allows the SNS topic to send messages to it.
After that, I published another message, and both queues received it.

Lesson: Subscribing alone is not enough. SNS can send messages to a queue only after the queue's access policy allows it.