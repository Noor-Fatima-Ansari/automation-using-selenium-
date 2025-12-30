from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

USERNAME = "noorfatima_luNgGd"
ACCESS_KEY = "nTLpiiAxV2a6sU8LB4Kg"

browsers = [
    ("Chrome", Options()),
    ("Edge", EdgeOptions())
]

for browser_name, options in browsers:

    options.set_capability("browserName", browser_name)
    options.set_capability("browserVersion", "latest")

    options.set_capability("bstack:options", {
        "os": "Windows",
        "osVersion": "11",
        "buildName": "Cross Browser Login Test",
        "sessionName": f"Login Test - {browser_name}"
    })

    driver = webdriver.Remote(
        command_executor=f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub",
        options=options
    )

    wait = WebDriverWait(driver, 10)

    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    inventory = wait.until(
        EC.presence_of_element_located((By.ID, "inventory_container"))
    )

    assert inventory.is_displayed()
    print(f"Login successful on {browser_name}")

    driver.quit()
