TIL (2026-12-26): An explicit deny overrides an allow

The role had an IAM policy that allowed `s3:GetObject`, but the request failed with `AccessDenied`.
The bucket policy had an explicit deny for that role, and an explicit deny overrides any allow.
I removed the deny from the bucket policy, and then the role could read the file again.

Lesson: When you get `AccessDenied`, read the reason in the error message before adding more permissions.