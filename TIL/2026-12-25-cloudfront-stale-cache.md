TIL (2026-12-25): CloudFront serves stale files until the TTL expires

I uploaded a new version of `app.js` to S3, but CloudFront still returned the old one.
CloudFront was still serving stale files because the TTL had not expired yet.
I fixed it by invalidating the cache, and then CloudFront fetched the new files from S3.
Next time, I will add a version to the file name so that CloudFront will treat it as a new file.

Lesson: Invalidation fixes the problem now. Versioned file names prevent it from happening again.