import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import os
driver=webdriver.Chrome()
url="https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"
driver.get(url)
time.sleep(1)
title =driver.title
print(title)
print("Website opened Successfully")
Name=driver.find_element(By.XPATH,'//*[@id="name"]')
Name.send_keys("Vaishnavi")
time.sleep(1)
Email=driver.find_element(By.XPATH,'//*[@id="email"]')
Email.send_keys("vaishnavi@gmail.com")
time.sleep(1)
Gender=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,'//*[@id="practiceForm"]/div[3]/div/div/div[2]/input'))
)
Gender.click()
time.sleep(1)
Mobile=driver.find_element(By.XPATH,'//*[@id="mobile"]')
Mobile.send_keys("9876543210")
time.sleep(1)

dob = WebDriverWait(driver,10).until(
    EC.presence_of_element_located((By.ID, "dob"))
)

dob.send_keys("03/02/2004")
time.sleep(2)
Subject=driver.find_element(By.XPATH,'//*[@id="subjects"]')
Subject.send_keys("Computer Science")
time.sleep(1)

Hobbies=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,'//*[@id="practiceForm"]/div[7]/div/div/div[2]/input'))
)
Hobbies.click()
time.sleep(1)

upload=driver.find_element(By.XPATH,'//*[@id="picture"]')
upload.send_keys("C:\\Users\\DELL\\Downloads\\my photo.png")
time.sleep(2)
address =WebDriverWait(driver,10).until(
    EC.presence_of_element_located((By.XPATH, "//textarea[@name='picture']"))
)
address.clear()
address.send_keys("Thiruvarur")
time.sleep(2)

State= WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR,"#state"))
)
State.click()
option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="state"]/option[3]'))
)
option.click()
time.sleep(2)

City= WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR,"#city"))
)
City.click()
Choice = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="city"]/option[3]'))
)
Choice.click()
time.sleep(2)

Submit = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="practiceForm"]/div[11]/input'))
)
Submit.click()
time.sleep(2)

