import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
driver.get('https://www.saucedemo.com')
driver.maximize_window()

userNameF= driver.find_element(By.ID, 'user-name')
passwordF= driver.find_element(By.ID, 'password')
buttonF=driver.find_element(By.ID, 'login-button')


userNameF.send_keys('standard_user')
passwordF.send_keys('secret_sauce')
buttonF.click()

title= driver.find_element(By.XPATH, "//span[@class='title']")
if title.text == 'Products':
    driver.switch_to.new_window()
    driver.get('https://www.saucedemo.com/inventory.html')
    time.sleep(2)
    first= driver.window_handles[0]
    driver.switch_to.window(first)
else:
    print('Unsuccessful login')

time.sleep(7)

