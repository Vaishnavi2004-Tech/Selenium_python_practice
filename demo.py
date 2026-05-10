import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver=webdriver.Chrome()
driver.get("https://www.demoblaze.com/")
driver.maximize_window()
time.sleep(2)
print("website opened Successfully")
#signin
signin_button = WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//*[@id='signin2']")))
signin_button.click()
print("signin button clicked successfully")
time.sleep(2)
#empty fields filup
driver.find_element(By.ID, "sign-username").send_keys("vaishnavi9876542@gmail.com")
driver.find_element(By.ID, "sign-password").send_keys("vaishnavi@2004")

signup_button_submit = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//*[@id='signInModal']/div/div/div[3]/button[2]"))
)
signup_button = WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//*[@id='signInModal']/div/div/div[3]/button[2]")))
signup_button.click()
print("signed up successfully")
time.sleep(2)

WebDriverWait(driver, 10).until(
    EC.alert_is_present()
)
alert = driver.switch_to.alert
print("Alert message:", alert.text)
alert.accept()
print("Signup successful - Alert handled")
time.sleep(2)
WebDriverWait(driver, 10).until(
    EC.invisibility_of_element_located((By.ID, "signInModal"))
)

print("Signup completed and modal closed")
time.sleep(2)


