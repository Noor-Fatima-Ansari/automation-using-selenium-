import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

driver = webdriver.Chrome()
driver.maximize_window()

query = "cars"
file_count = 1



for i in range(1, 3):
    driver.get(f"https://www.ebay.com/sch/i.html?_nkw={query}&_sacat=0&_from=R40&_pgn={i}")
    wait = WebDriverWait(driver, 10)
    wait.until(
        EC.presence_of_all_elements_located(
            (By.XPATH, "//li[contains(@class,'s-card--horizontal')]")
        )
    )

    data = driver.find_elements(By.XPATH, "//li[contains(@class,'s-card--horizontal')]")
    print(data)
    for d in data:
        html_data = d.get_attribute("outerHTML")
        print(html_data)
        # WebDriverWait(driver=driver, timeout=5).until(EC.presence_of_element_located((By.XPATH, ".//div[@class='s-card__title']//span[1]")))
        with open(f"data/file{file_count}.html", "w", encoding="utf-8") as f:
            f.write(html_data)

        file_count += 1

driver.quit()
