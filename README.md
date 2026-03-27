# 📰 Web Scraper for EL PAÍS Opinion Articles

## 📌 Objective

This project is a Python-based web scraper that extracts the latest opinion articles from the Spanish news website EL PAÍS.

---

## 🚀 Features

* Extracts top 5 opinion articles
* Retrieves:

  * Title (Spanish)
  * Article content
  * Main image
* Translates titles into English
* Downloads article images locally
* Identifies repeated words across articles

---

## 🛠️ Technologies Used

* Python
* Selenium WebDriver
* Requests
* Googletrans (for translation)

---

## 📂 Project Structure

Browserstack_assignment/
│── main.py
│── browserstack.yml
│── images/ (downloaded images)
│── log/ (execution logs)

---

## ▶️ How to Run

### 1. Install dependencies

pip install selenium requests googletrans==4.0.0-rc1

### 2. Run the script locally

python main.py

---

## 🌐 BrowserStack Integration

The project includes BrowserStack configuration for cross-browser testing.

However, execution on BrowserStack could not be completed due to account access limitations (invalid/expired access key).

The script works successfully in the local Selenium environment.

---

## 📊 Output

* Displays article titles and content
* Translated English titles
* Downloads images
* Shows repeated words (if any)

---

## ⚠️ Challenges Faced

* Handling dynamic content using Selenium
* Fixing stale element reference errors
* Managing missing elements in some articles
* BrowserStack authentication issues

---

## ✅ Conclusion

The scraper successfully extracts and processes real-time news data.
It demonstrates web automation, error handling, and data processing using Python.

---

## 👩‍💻 Author

Rutuja
