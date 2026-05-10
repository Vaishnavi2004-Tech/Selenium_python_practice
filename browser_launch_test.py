import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
print("Opened website successfully")
driver.maximize_window()
time.sleep(2)
#interact with the login button
driver.find_element(By.ID,"user-name"). send_keys("standard_user")
driver.find_element(By.ID,"password"). send_keys("secret_sauce")
login_button= WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH , "//*[@id='login-button']"))
)