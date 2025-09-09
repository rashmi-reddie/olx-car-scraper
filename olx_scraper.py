import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_olx_car_covers():
    url = "https://www.olx.in/items/q-car-cover"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    items = []
    for ad in soup.find_all("li", class_="EIR5N"):
        title_tag = ad.find("span", {"data-aut-id": "itemTitle"})
        price_tag = ad.find("span", {"data-aut-id": "itemPrice"})
        location_tag = ad.find("span", {"data-aut-id": "item-location"})

        title = title_tag.text.strip() if title_tag else "N/A"
        price = price_tag.text.strip() if price_tag else "N/A"
        location = location_tag.text.strip() if location_tag else "N/A"

        items.append({
            "Title": title,
            "Price": price,
            "Location": location
        })

   
    df = pd.DataFrame(items)
    df.to_csv("olx_car_cover_results.csv", index=False, encoding="utf-8")
    print("Results saved to olx_car_cover_results.csv")

if __name__ == "__main__":
    scrape_olx_car_covers()
