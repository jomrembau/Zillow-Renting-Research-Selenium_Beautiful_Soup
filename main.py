import requests
from bs4 import BeautifulSoup
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

google_link = "https://docs.google.com/forms/d/e/1FAIpQLSfrMcr4I0Z-y5Bazv98__rCROwDmUgwaLENQtJ6qVUJ6QwuFg/viewform"

response = requests.get("https://appbrewery.github.io/Zillow-Clone/")
zillow_webpage = response.text

soup = BeautifulSoup(zillow_webpage, "html.parser")

property_address_list = []
price_list = []
clean_price_list = []

prop_add = soup.find_all("address")
price = soup.find_all("span", class_ = "PropertyCardWrapper__StyledPriceLine" )

for x in prop_add:
    property_address_list.append(x.text)
property_address_list = [x.replace("\n", "").strip() for x in property_address_list]

for p in  price:
    price_list.append(p.text)

#removing all unnecessary characters from the price
for price in price_list:
    new_p = re.split(r"[\/+]", price)[0]
    new_p = re.sub(r"[,: ]", "", new_p)
    clean_price_list.append(new_p)


options = Options()
driver = webdriver.Chrome(options=options)

driver.get(google_link)



for x in range(0,len(property_address_list)):
    property_address_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input'))
    )

    price_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'))
    )

    submit_btn = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span'))
    )

    property_address_input.click()
    property_address_input.send_keys(property_address_list[x])
    price_input.click()
    price_input.send_keys(clean_price_list[x])
    submit_btn.click()

    submit_another = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/div[4]/a'))
    )
    submit_another.click()


input("Press Enter to close the browser...")
driver.quit()


