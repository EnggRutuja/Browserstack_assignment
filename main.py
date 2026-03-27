import time
import requests
import string
from collections import Counter
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from googletrans import Translator

# Setup driver
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

# Open Opinion page
driver.get("https://elpais.com/opinion/")

# Wait for articles
wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article")))

# Collect valid article links
article_elements = driver.find_elements(By.CSS_SELECTOR, "article a")
links = []

for elem in article_elements:
    href = elem.get_attribute("href")
    if href and "/opinion/" in href and ".html" in href:
        links.append(href)

# Remove duplicates and take first 5
links = list(dict.fromkeys(links))[:5]

print("\n✅ Article links collected:")
for link in links:
    print(link)

# Translator setup
translator = Translator()
translated_titles = []

# Process each article
for i, link in enumerate(links):
    try:
        print(f"\n🔗 Opening Article {i+1}: {link}")
        driver.get(link)

        # Wait for title text
        wait.until(lambda d: d.find_element(By.TAG_NAME, "h1").text != "")

        title = driver.find_element(By.TAG_NAME, "h1").text.strip()

        if not title:
            print("⚠️ Skipping article (empty title)")
            continue

        print(f"📰 Title (Spanish): {title}")

        # Retry logic for dynamic content
        content = ""
        for attempt in range(2):
            try:
                paragraphs = driver.find_elements(By.TAG_NAME, "p")
                content = " ".join([p.text for p in paragraphs[:5] if p.text.strip()])
                if content:
                    break
            except:
                time.sleep(2)

        print(f"📄 Content: {content[:200]}...")

        # Download image
        try:
            images = driver.find_elements(By.TAG_NAME, "img")
            if images:
                img_url = images[0].get_attribute("src")
                img_data = requests.get(img_url, timeout=10).content
                with open(f"image_{i+1}.jpg", "wb") as f:
                    f.write(img_data)
                print("✅ Image downloaded")
            else:
                print("❌ No image found")
        except:
            print("❌ Image download failed")

        # Translate title
        try:
            translated = translator.translate(title, dest='en').text
            translated_titles.append(translated)
            print(f"🌍 Translated Title: {translated}")
        except:
            print("❌ Translation failed")

    except Exception as e:
        print(f"⚠️ Skipping article {i+1} due to error: {e}")

# Analyze repeated words
print("\n🔁 Repeated Words (more than 2 times):")

all_words = " ".join(translated_titles).lower()
all_words = all_words.translate(str.maketrans('', '', string.punctuation))
words = all_words.split()

count = Counter(words)

found = False
for word, freq in count.items():
    if freq > 2:
        print(f"{word}: {freq}")
        found = True

if not found:
    print("No words repeated more than twice.")

# Close browser
driver.quit()
