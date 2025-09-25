import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"   
OUTPUT_FILE = "headlines.txt"

def fetch_headlines(url):
    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("❌ Error fetching the page:", e)
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all headlines (BBC uses <h2>)
    headlines = [h2.get_text(strip=True) for h2 in soup.find_all("h2")]
    return headlines

def save_to_file(headlines, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for i, line in enumerate(headlines, 1):
            f.write(f"{i}. {line}\n")

def main():
    print("🌐 Fetching headlines...")
    headlines = fetch_headlines(URL)
    if not headlines:
        print("No headlines found.")
        return
    save_to_file(headlines, OUTPUT_FILE)
    print(f"✅ Saved {len(headlines)} headlines to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
