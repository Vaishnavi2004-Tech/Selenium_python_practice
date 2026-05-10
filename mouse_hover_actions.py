import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
driver = webdriver.Chrome()
url="https://practice.expandtesting.com/hovers"
driver.get(url)
driver.maximize_window()
time.sleep(2)
actions=ActionChains(driver)
hower_element=driver.find_element(By.XPATH,'//*[@id="core"]/div/div/div[1]/img')
actions.move_to_element(hower_element).perform()
time.sleep(2)
print("step1 ok")
hower_element=driver.find_element(By.XPATH,'//*[@id="core"]/div/div/div[2]/img')
actions.move_to_element(hower_element).perform()
time.sleep(2)
print("step2 ok")
hower_element=driver.find_element(By.XPATH,'//*[@id="core"]/div/div/div[3]/img')
actions.move_to_element(hower_element).perform()
time.sleep(2)
print("step3 ok")
driver.quit()