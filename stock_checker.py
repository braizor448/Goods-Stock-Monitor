
import requests
import json
from bs4 import BeautifulSoup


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

        # JSON-LD の中から availability を探す
        def find_availability(obj):
            if isinstance(obj, dict):
                if "availability" in obj:
                    return obj["availability"]

                for value in obj.values():
                    result = find_availability(value)
                    if result:
                        return result

            elif isinstance(obj, list):
                for item in obj:
                    result = find_availability(item)
                    if result:
                        return result

            return None

        availability = find_availability(data)

        if availability == "https://schema.org/InStock":
            return "IN_STOCK"

        elif availability == "https://schema.org/OutOfStock":
            return "OUT_OF_STOCK"

    return "UNKNOWN"


def detect_site(url):
    if "yostarkr.store" in url:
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
