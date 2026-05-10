import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
driver = webdriver.Chrome()
url="https://www.saucedemo.com/"
time.sleep(1)
driver.get(url)
driver.maximize_window()
time.sleep(2)
input_field=driver.find_element(By.XPATH,'//*[@id="user-name"]')
input_field.send_keys("my name is vaishnavi but i dont need to type my user name")

time.sleep(2)
actions=ActionChains(driver)
time.sleep(1)
actions.click(input_field).key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
time.sleep(4)
actions.send_keys(Keys.ESCAPE).perform()
time.sleep(3)
input_field=driver.find_element(By.ID,"user-name")
input_field.send_keys("vaishnavi")
time.sleep(2)
driver.quit()