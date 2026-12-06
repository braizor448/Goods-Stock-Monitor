
import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def fetch_page(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()
    return response.text


def parse_cafe24(html):
    soup = BeautifulSoup(html, "html.parser")

    scripts = soup.find_all(
        "script",
        type="application/ld+json"
    )

    for script in scripts:
        try:
            data = json.loads(script.string or script.get_text())
        except (json.JSONDecodeError, TypeError):
            continue

        # availability を探す
        def find_availabilities(obj):
            results = []

            if isinstance(obj, dict):
                if "availability" in obj:
                    results.append(obj["availability"])

                for value in obj.values():
                    results.extend(find_availabilities(value))

            elif isinstance(obj, list):
                for item in obj:
                    results.extend(find_availabilities(item))

            return results

        availabilities = find_availabilities(data)

        if "https://schema.org/InStock" in availabilities:
            return "IN_STOCK"

        elif "https://schema.org/OutOfStock" in availabilities:
            return "OUT_OF_STOCK"

    return "UNKNOWN"


def detect_site(url):
    hostname = urlparse(url).hostname

    if hostname == "yostarkr.store" or (
        hostname and hostname.endswith(".yostarkr.store")
    ):
        return "cafe24"

    return None


def check_stock(url):
    site = detect_site(url)

    if site == "cafe24":
        try:
            html = fetch_page(url)
            return parse_cafe24(html)

        except requests.RequestException:
            return "UNKNOWN"

    return "UNKNOWN"
