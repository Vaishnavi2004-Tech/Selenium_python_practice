import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
driver = webdriver.Chrome()
url="https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
driver.get(url)
driver.maximize_window()
time.sleep(2)
driver.switch_to.new_window()
time.sleep(2)
driver.get("https://www.tutorialspoint.com/selenium/practice/dynamic-prop.php")
time.sleep(3)
total_tabs=len(driver.window_handles)
print(total_tabs)
time.sleep(3)
value=driver.window_handles
print(value)
current_tab=driver.current_window_handle
print(current_tab)
time.sleep(3)
first_tab=driver.window_handles[0]
driver.switch_to.window(first_tab)
time.sleep(2)
driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div/div[1]/div/div[2]/div[2]/form/div[4]/p')
time.sleep(2)