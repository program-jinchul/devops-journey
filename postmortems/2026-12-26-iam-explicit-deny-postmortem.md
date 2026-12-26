Postmortem (2026-12-26): S3 read failed with AccessDenied despite an IAM allow

Symptom: When the role tried to read `test.txt`, the request failed with `AccessDenied`.
Cause: The bucket policy had an explicit deny for that role, even though the IAM policy was correct.
Fix: I removed the bucket policy. After that, the role was able to read `test.txt`.
Prevention: Back up the bucket policy before changing it, and remove only the statement that causes the problem, not the whole policy.