import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
driver = webdriver.Chrome()
url="https://demo.guru99.com/test/simple_context_menu.html"
driver.get(url)
driver.maximize_window()
time.sleep(2)
actions=ActionChains(driver)
right=driver.find_element(By.XPATH,'//*[@id="authentication"]/span')
actions.context_click(right).perform()
time.sleep(2)
# print("right clicked successfully")
# driver.switch_to.alert.accept()
# time.sleep(2)
driver.quit()