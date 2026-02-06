import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


def scrape_wikipedia(url: str):
    response = requests.get(url, headers=HEADERS, timeout=10)

    if response.status_code != 200:
        raise Exception(f"{response.status_code} Client Error")

    soup = BeautifulSoup(response.text, "html.parser")

    # Title
    title = soup.find("h1").get_text(strip=True)

    # Summary (first paragraph)
    summary_tag = soup.find("p")
    summary = summary_tag.get_text(strip=True) if summary_tag else ""

    # Sections
    sections = []
    for h2 in soup.find_all("h2"):
        span = h2.find("span", class_="mw-headline")
        if span:
            sections.append(span.get_text(strip=True))

    return {
        "title": title,
        "summary": summary,
        "sections": sections,
        "raw_html": response.text
    }
