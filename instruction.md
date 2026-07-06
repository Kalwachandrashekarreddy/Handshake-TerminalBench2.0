There is an Apache-style access log at `/app/access.log` in your working
directory. Each line is one HTTP request in the standard combined-log
shape, with the client IP as the first token, the request method and
path inside the quoted field, and a status code at the end.

Open the log, summarize what's in it, and save your findings to
`/app/report.json`. The grader will check that the file parses as JSON
and that its contents match the log — exact file name and location
matter, and the summary needs to be correct, not just present.

There are a few small things to get right:

1. `/app/report.json` must exist and be a valid JSON object (a
   top-level `{ ... }`, not a list or scalar).
2. The object should have exactly the keys `total_requests`,
   `unique_ips`, and `top_path` — nothing extra, nothing missing.
3. `total_requests` should be a non-negative integer equal to the
   number of non-empty request lines in the log.
4. `unique_ips` should be a positive integer equal to the number of
   distinct client IP addresses that appear.
5. `top_path` should be a non-empty string naming the path that was
   requested most often. If two paths are tied for the top, use the
   one that appeared first in the log. Just the path itself — no
   query string, no fragment, no method.

That's the whole task.
