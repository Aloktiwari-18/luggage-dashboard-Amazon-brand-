from playwright.sync_api import sync_playwright
import pandas as pd
import time

brands = ["Safari luggage", "Skybags luggage", "VIP luggage", "American Tourister luggage"]

def scrape():
    products = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        for brand in brands:
            for page_num in range(1, 4):  # 3 pages scrape karega
                print(f"Scraping {brand} - Page {page_num}")

                url = f"https://www.amazon.in/s?k={brand.replace(' ', '+')}&page={page_num}"
                page.goto(url)
                page.wait_for_selector("div.s-main-slot")

                items = page.query_selector_all("div.s-main-slot div[data-component-type='s-search-result']")

                # items = page.query_selector_all("div.s-main-slot div[data-component-type='s-search-result']")

                for item in items:
                    try:
                        name = item.query_selector("h2 span").inner_text()
                        price = item.query_selector(".a-price-whole").inner_text()
                        rating = item.query_selector(".a-icon-alt").inner_text().split()[0]

                        products.append({
                            "brand": brand.split()[0],
                            "name": name,
                            "price": int(price.replace(",", "")),
                            "rating": float(rating),
                            "review_count": 100
                        })

                    except:
                        continue

        browser.close()

    df = pd.DataFrame(products)
    df.drop_duplicates(subset=["name"], inplace=True)

    df.to_csv("data/raw/products.csv", index=False)
    print(f"Total products scraped: {len(df)}")

if __name__ == "__main__":
    scrape()