"""
Web scraping with Selenium
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def scrape_page(url: str) -> str:
    options = Options()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    driver.get(url)
    content = driver.find_element("tag name", "body").text
    driver.quit()
    return content
