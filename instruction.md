Parse the access log located at `/app/data/access.log` and write a summary JSON report to `/app/report.json`.

The output JSON file must contain exactly the following keys:

- `total_requests`: The total number of request rows in the log file.
- `unique_ips`: The total number of unique IP addresses found in the log file.
- `top_path`: The single most frequently requested path string (e.g., "/index.html").

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
