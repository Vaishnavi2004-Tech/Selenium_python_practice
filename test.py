import time
from selenium import webdriver
from selenium.webdriver.common.by import By #interact with browser
from selenium.webdriver.support.ui import WebDriverWait
browser= webdriver.Chrome()
browser.get("https://practicetestautomation.com/practice-test-login/")
print ("browser opened")
time.sleep(2)
browser.maximize_window()
title=browser.title #print title
print(title)
time.sleep(2)
username=browser.find_element(By.ID,"username") #find-element (locator)
username.send_keys("student")
time.sleep(2)
password=browser.find_element(By.XPATH,"//*[@id='password']")
password.send_keys("Password123")
time.sleep(2)
submit=browser.find_element(By.CLASS_NAME,"btn")
submit.click()
time.sleep(2)
print("login successful")