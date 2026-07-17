An Apache-style access log is at /app/access.log. Each non-empty line is one HTTP request. The client IP is the first whitespace-separated field on the line. The request path is the first path token inside the quoted request (for example, in GET /index.html HTTP/1.1 the path is /index.html).

Write a JSON report to /app/report.json with exactly these top-level keys and no others:
- "total_requests": integer count of non-empty lines in /app/access.log
- "unique_ips": integer count of distinct client IP addresses in the log
- "top_path": string path that appears on the most requests; if multiple paths tie for the highest count, use the lexicographically smallest path

Do not modify /app/access.log. The report must be valid JSON.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
