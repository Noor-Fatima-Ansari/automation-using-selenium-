# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# driver = webdriver.Chrome()
# driver.get("https://www.saucedemo.com/")
# driver.maximize_window()

# userNames = [
#     'standard_user',
#     'locked_out_user',
#     'problem_user',
#     'performance_glitch_user',
#     'error_user',
#     'visual_user'
# ]
# password = 'secret_sauce'

# for user in userNames:
#     userNameData = driver.find_element(By.ID, 'user-name')
#     passwordData = driver.find_element(By.ID, 'password')
#     button = driver.find_element(By.ID, 'login-button')

#     userNameData.clear()
#     passwordData.clear()

#     userNameData.send_keys(user)
#     passwordData.send_keys(password)
#     button.click()

#     time.sleep(2)

#     try:
#         afterLogin = driver.find_element(By.XPATH, "//span[@class='title']")
#         if afterLogin.text == 'Products':
#             print(f"{user}: Login successful")

#             # logout
#             driver.find_element(By.ID, "react-burger-menu-btn").click()
#             time.sleep(2)
#             driver.find_element(By.ID, "logout_sidebar_link").click()
#         else:
#             print(f"{user}: not successful")

#     except:
#         print(f"{user}: not successful")

# driver.quit()






from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()

userNames = [
'standard_user',
'locked_out_user',
'noor',
'problem_user',
'performance_glitch_user',
'error_user',
'visual_user'
]
password = 'secret_sauce'
for user in userNames:
    userNameData = driver.find_element(By.ID, 'user-name')
    passwordData = driver.find_element(By.ID, 'password')
    button = driver.find_element(By.ID, 'login-button')
    passwordData.clear()
    userNameData.clear()
    time.sleep(2)
    passwordData.clear()
    userNameData.send_keys(user)
    passwordData.send_keys(password)
    button.click()

    time.sleep(2)

    try:
        afterLogin = driver.find_element(By.XPATH, "//span[@class='title']")
        if afterLogin.text == 'Products':
            print(f"{user}: Login successful")

            # logout
            driver.find_element(By.ID, "react-burger-menu-btn").click()
            time.sleep(2)
            driver.find_element(By.ID, "logout_sidebar_link").click()
        else:
            print(f"{user}: not successful")

    except:
        print(f"{user}: not successful")

driver.quit()
