import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Change the URL as needed
URL = "https://news.ycombinator.com"


def main():
    """Fetch the page and return a list of headlines."""
    print(f"Scrapping: {URL}")
    print(f"Time started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    headlines = scrape_headlines(URL)

    if not headlines:
        print(f"No headlines found.")
    else:
        print(f"Found {len(headlines)} headline(s):")
        for i, headline in enumerate(headlines, start=1):
            print(f"{i}. {headline}")

    print(f"\nFinished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


def scrape_headlines(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; MyScrapper/1.0)",
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching page: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []
    for title in soup.select("span.titleline > a"):
        text = title.get_text(strip=True)
        if text:
            headlines.append(text)

    return headlines


if __name__ == "__main__":
    main()
