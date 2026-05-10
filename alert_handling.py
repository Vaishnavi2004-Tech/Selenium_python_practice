import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver=webdriver.Chrome()
url="https://demo.automationtesting.in/Alerts.html"
driver.get(url)
time.sleep(2)
driver.maximize_window()
#step 1 (OK)
wait=WebDriverWait(driver,10)
simple_alert=wait.until(
    EC.element_to_be_clickable((By.XPATH,'//*[@id="OKTab"]/button'))
)
simple_alert.click()
alert=driver.switch_to.alert
time.sleep(2)
alert.accept()
time.sleep(2)
print("step1 : ok")
#step 2 (OK,cansel)

driver.find_element(By.XPATH,'/html/body/div[1]/div/div/div/div[1]/ul/li[2]/a').click()
time.sleep(2)
confirm_alert=wait.until(
    EC.element_to_be_clickable((By.XPATH,'//*[@id="CancelTab"]/button'))
)
confirm_alert.click()
time.sleep(2)
confirm_alert=driver.switch_to.alert
time.sleep(2)
confirm_alert.accept()
time.sleep(2)

confirm_alert.click()
confirm_alert=driver.switch_to.alert
time.sleep(2)
confirm_alert.dismiss()
time.sleep(2)

driver.quit()

