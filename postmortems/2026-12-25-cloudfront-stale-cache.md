Postmortem (2026-12-25): CloudFront served a stale file after a deployment

Symptom: Even after I uploaded v2 to S3, CloudFront kept serving v1 for about 10 minutes.
Cause: The edge location had cached v1, and the default TTL (24 hours) had not expired yet.
Fix: I created an invalidation for `/app.js`. After that, the first request returned v2 with a cache miss.
Prevention: Use versioned file names (`app.v3.js`). The new name had never been cached, so CloudFront returned v3 without an invalidation.