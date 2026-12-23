Postmortem (2026-12-23): Key pair not shown in Launch Template

Symptom: The new key pair "lab-key" did not appear in the Launch Template key pair list, even after refreshing.
Cause: The key pair was created in a different region, while the Launch Template was being created in ap-northeast-2. Key pairs are region-scoped.
Action: Deleted the key pair in the wrong region, recreated it in ap-northeast-2, and replaced the local .pem file.
Prevention: Check the region in the console header before creating any resource, especially when working across multiple browser tabs.