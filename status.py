import json
from pathlib import Path

import requests
from bs4 import BeautifulSoup

from mailer import send_email


def check_status(site):
    try:
        page = requests.get(site["site"], timeout=10)
    except requests.RequestException:
        return False

    # A page can load and still show the wrong content.
    soup = BeautifulSoup(page.text, "html.parser")
    heading = soup.find("h1", class_="site-title")
    return heading is not None and heading.get_text(strip=True) == site["text"]


def main():
    with Path(__file__).with_name("sites.json").open(encoding="utf-8") as file:
        sites = json.load(file)

    for site in sites:
        if not check_status(site):
            send_email({"subject": f"{site['site']} is down", "body": ""})


if __name__ == "__main__":
    main()
