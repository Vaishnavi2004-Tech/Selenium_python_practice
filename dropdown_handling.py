import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver=webdriver.Chrome()
url="https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"
driver.get(url)
time.sleep(2)
element = WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,'//*[@id="headingOne"]/button'))
)
element.click()
time.sleep(2)
text_box= WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR,"#navMenus > li:nth-child(1) > a"))
)
text_box.click()
time.sleep(2)
print("dropdown select successfully")
