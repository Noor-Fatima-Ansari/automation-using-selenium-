from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests
from requests.auth import HTTPBasicAuth
from selenium.webdriver.edge.service import Service



TESTRAIL_URL = "https://sqa1prac.testrail.io/"
API_KEY = "ou/CN0EBNPcojuf9gs0G-WVJ.L.SSBusswceq4l9N"
USERNAME = "noorfatima1233444@gmail.com"
test_id = 13


def appliedAutomation(test_id, status_id, comment):
    url = f"{TESTRAIL_URL}index.php?/api/v2/add_result/{test_id}"

    payload = {
        "status_id": status_id,
        "comment": comment
    }

    response = requests.post(
        url,
        json=payload,
        auth=HTTPBasicAuth(USERNAME, API_KEY)
    )

    return response.status_code




def get_driver():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    return driver


def login(driver):
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

# case 1
# def loginTest():
#     driver = get_driver()
#     try:
#         login(driver)
#         title = driver.find_element(By.CLASS_NAME, "title").text
#         assert title == "Products"
#         appliedAutomation(105, 1, "Login successful")
#         print("TC-38 Passed: Login successful")
#     except Exception as e:
#         appliedAutomation(105, 5, f"Login failed: {e}")
#         print("TC-38 Failed")
#     finally:
#         driver.quit()

# # case 2
# def titleCheck():
#     driver = get_driver()
#     try:
#         login(driver)
        
#         title = driver.find_element(By.CLASS_NAME, "title").text
#         assert title == "Products"
#         appliedAutomation(106, 1, "Title verified")
#         print("TC-39 Passed: Title found")
#     except Exception as e:
#         appliedAutomation(106, 5, f"Title not found: {e}")
#         print("TC-39 Failed")
#     finally:
#         driver.quit()


# case 3
def buttonClick():
    driver = get_driver()
    try:
        login(driver)
        btn = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
        assert btn.is_displayed()
        btn.click()
        appliedAutomation(107, 1, "Add to cart clicked")
        print("TC-40 Passed: Button clicked")
    except Exception as e:
        appliedAutomation(107, 5, f"Button not clickable: {e}")
        print("TC-40 Failed")
    finally:
        driver.quit()




# loginTest()
# titleCheck()
buttonClick()
