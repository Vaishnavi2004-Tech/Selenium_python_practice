import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import requests
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.select import Select
# from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
url="https://jqueryui.com/"
driver.get(url)
driver.maximize_window()
time.sleep(2)
links=driver.find_elements(By.TAG_NAME,"a")
total_links=len(links)
print(total_links)

time.sleep(2)

for link in links:
    href=link.get_attribute('href')
    if href:
        try:
            response=requests.get(href,timeout=5)
            if response.status_code>=400:
                print(f"Broken link = {href}(status code = {response.status_code})")
        except requests. exceptions.RequestException as e:
            print(f"Error accessing {href}: {e}")

driver.quit()
