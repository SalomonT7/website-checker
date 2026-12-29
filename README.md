# Website status checker

Written with AI assistance while following [Shane Lee · Writing a Website Status Checker with Python Web Scraping](https://www.youtube.com/watch?v=r00y5Sk1KK8).

## Setup

Tested with Python 3.12. From the repository root, create and activate a virtual environment.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell use `.\.venv\Scripts\Activate.ps1` for activation.

## Run the exercise

[Load the sites](https://www.youtube.com/watch?v=r00y5Sk1KK8&t=40s), [check the heading](https://www.youtube.com/watch?v=r00y5Sk1KK8&t=378s), then [send an alert](https://www.youtube.com/watch?v=r00y5Sk1KK8&t=493s).

The checker reads `sites.json`. Each entry pairs a URL in `site` with its expected heading in `text`. Requests fetches the HTML. Beautiful Soup finds the first `h1` with the class `site-title`. A matching title produces no output. A missing or different heading or a failed request triggers an email.

The instructor uses an existing email helper. This version supplies a small helper that sends to a local SMTP listener on port 1025. The default addresses use the reserved `.test` domain. For a local demo, run the following commands from the repository root in separate terminals with the environment activated.

1. Start a temporary inbox with `python -m pip install aiosmtpd==1.4.6` followed by `python -m aiosmtpd -n -l 127.0.0.1:1025`.
2. In a new, empty folder outside the repository, create `index.html` containing `<h1 class="site-title">Practice Site</h1>`. In that folder run `python -m http.server 8080 --bind 127.0.0.1`.
3. From the repository root run `python status.py`. Change the heading in your HTML and rerun the script. The inbox should display the subject `http://127.0.0.1:8080/ is down`.

Stop both servers with Ctrl+C. Real delivery requires a configured local SMTP relay and valid `ALERT_FROM` and `ALERT_TO` environment variables. Use `SMTP_PORT` to change the local port. The script makes a single pass. The [scheduling lesson](https://www.youtube.com/watch?v=r00y5Sk1KK8&t=699s) uses cron. A daily 6 AM example is `0 6 * * * /path/to/.venv/bin/python /path/to/status.py`. No job is installed.
