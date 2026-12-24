T9 Handling response:

Reply = untrusted text: parse in try/except
Streaming = token-by-token (SSE-like), better UX
Batch = many requests at once, cheaper, slower
429/5xx/timeout -> retry with backoff + jitter, cap retries
Retry only idempotent calls

Batch choose over normal call: where cost matters more than speed 

Que1. Why wrap json.loads in try/except?
ans json.loads raises JSONDecodeError when the reply isn't valid JSON, for example when the model wraps it in prose or a markdown fence.
 The try/except lets your code handle that (retry, fall back, log) instead of crashing.

Que2.What should you do after a 429, and what should you avoid?
ans  avoiding instant retries and using exponential backoff. Backoff doubles: 1s, 2s, 4s, 8s, not 1, 2, 3. Add a small random jitter, and cap the retries at 3 or so.