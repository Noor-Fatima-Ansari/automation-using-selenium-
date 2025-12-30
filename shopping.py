import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("http://www.automationpractice.pl/index.php")
# driver.get("http://www.automationpractice.pl/index.php?controller=authentication&back=addresses")
wait = WebDriverWait(driver, 25)
actions = ActionChains(driver)
random_integer1 = random.randint(1, 10)
random_integer2 = random.randint(1, 10)
women = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@id='block_top_menu']//a[@title='Women']")))
women.click()

target_ids = ["1", "4","5"]
for product_id in target_ids:
    product = wait.until(EC.presence_of_element_located((
        By.XPATH, f"//li[contains(@class,'ajax_block_product') and .//a[@data-id-product='{product_id}']]"
    )))

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product)
    time.sleep(1)

    actions.move_to_element(product).perform()
    time.sleep(1)

    try:
        add_btn = product.find_element(By.CSS_SELECTOR, f"a.ajax_add_to_cart_button[data-id-product='{product_id}']")
        if add_btn.is_displayed() and add_btn.is_enabled():
            print(f"Clicking Add to Cart for product ID: {product_id}")
            add_btn.click()
            time.sleep(1)
            continue
    except:
        pass

    try:
        compare_btn = product.find_element(By.CSS_SELECTOR, f"a.add_to_compare[data-id-product='{product_id}']")
        if compare_btn.is_displayed() and compare_btn.is_enabled():
            print(f"Clicking Compare for product ID: {product_id}")
            compare_btn.click()
            time.sleep(1)
    except:
        print(f"No clickable button found for product ID: {product_id}")



try:
    compare_click_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'bt_compare')]")))
    compare_click_btn.click()
    print("Clicked Compare button at top.")
except:
    print("Compare button not clickable.")

time.sleep(5)


try:
    wait.until(EC.presence_of_element_located((By.ID, "product_comparison")))
    products = driver.find_elements(By.CSS_SELECTOR, "td.ajax_block_product.comparison_infos")
    time.sleep(4)
    for product in products:
        try:
            # wait.until(EC.element_to_be_clickable(By.CSS_SELECTOR, "div.button-container > a.ajax_add_to_cart_button"))
            add_btnss = product.find_elements(By.CSS_SELECTOR, "div.button-container > a.ajax_add_to_cart_button")
            if not add_btnss:
                print("No enabled Add to Cart button for this product.")
                continue

            adding_btn = add_btnss[0]
            if adding_btn.is_displayed() and adding_btn.is_enabled():
                product_id = adding_btn.get_attribute("data-id-product")
                print(f"Clicking Add to Cart for product ID: {product_id}")
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", adding_btn)
                adding_btn.click()
                print("clickedddd add to cart")
                time.sleep(1)
        except Exception as e:
            print("Error handling product:", e)
except Exception as e:
    print("Nothing can be added to cart:", e)




popup_checkout = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//a[@title='Proceed to checkout' and contains(@class,'button-medium')]")))
driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", popup_checkout
)

popup_checkout.click()
print("Clicked checkout from popup")
time.sleep(3)


   

wait.until(EC.presence_of_element_located((By.ID, "cart_summary")))
summary_checkout = wait.until(    EC.element_to_be_clickable((By.XPATH,"//p[contains(@class,'cart_navigation')]//a[@title='Proceed to checkout']")))
driver.execute_script("arguments[0].scrollIntoView({block:'center'});", summary_checkout)
time.sleep(1)
summary_checkout.click()
print("checkout on summary page")
        
wait.until(EC.presence_of_all_elements_located((By.ID,"create-account_form")))
driver.find_element(By.ID,"email_create").send_keys(f"helloNoor{random_integer1}{random_integer2}33333221@gmail.com")
time.sleep(3)
driver.find_element(By.ID,"SubmitCreate").click()
print("email entered succesfull")


wait.until(EC.presence_of_all_elements_located((By.ID, "account-creation_form")))
driver.find_element(By.ID,"id_gender2").click()
print("clicked mrs")
time.sleep(2)
driver.find_element(By.ID,"customer_firstname").send_keys("Noor")
time.sleep(2)
driver.find_element(By.ID,"customer_lastname").send_keys("Fatima")
time.sleep(2)
driver.find_element(By.ID,"passwd").send_keys("noor123") 
day = wait.until(EC.presence_of_element_located((By.ID, "days")))
Select(day).select_by_value("7")
time.sleep(2)
month = wait.until(EC.presence_of_element_located((By.ID, "months")))
Select(month).select_by_value("12")
time.sleep(2)
year = wait.until(EC.presence_of_element_located((By.ID, "years")))
Select(year).select_by_value("2004")
time.sleep(2)
wait.until(EC.element_to_be_clickable((By.ID,"submitAccount")))
driver.find_element(By.ID,"submitAccount").click()
print("Acount submitted sucessfull")
    


# wait.until(EC.presence_of_element_located((By.XPATH,"//a[@title='Add my first address']")))
# driver.find_element(By.XPATH,"//a[@title='Add my first address']").click()
wait.until(EC.presence_of_all_elements_located((By.ID, "add_address")))
driver.find_element(By.ID,"address1").send_keys("tdm city, Pakistan")
time.sleep(2)
driver.find_element(By.ID,"city").send_keys("Tando Adam")
time.sleep(2)
selectState= Select(driver.find_element(By.ID,"id_state"))
selectState.select_by_visible_text("Alaska")
time.sleep(2)
driver.find_element(By.ID,"postcode").send_keys("80806")
time.sleep(2)
driver.find_element(By.ID,"phone").send_keys("71715")
time.sleep(2)
driver.find_element(By.ID,"phone_mobile").send_keys("0304717715")
time.sleep(2)
driver.find_element(By.ID,"submitAddress").click()
time.sleep(2)
print("adrress saved click")




proceed_address = wait.until(
    EC.element_to_be_clickable((By.NAME, "processAddress")))

driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", proceed_address)

proceed_address.click()
print("proceed")


# order_history = wait.until(EC.element_to_be_clickable((
#     By.XPATH, "//a[span[contains(text(),'Order history and details')]]"
# )))
# order_history.click()
# print("Order history opened")


# selectAdr.select_by_visible_text("Happy coding hehe!")
# checkout_btn = driver.find_element(
# By.XPATH, "//button[@name='processAddress' and .//span[contains(text(),'Proceed to checkout')]]")
# checkout_btn.click()
tick = wait.until(
    EC.presence_of_element_located((By.ID,"cgv")))
driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", tick)
driver.find_element(By.ID,"cgv").click()
# driver.find_element(By.XPATH,"//button[@name='processCarrier]").click()
proceed_shipping = wait.until(EC.element_to_be_clickable((By.NAME, "processCarrier")))
driver.execute_script("arguments[0].scrollIntoView({block:'center'});", proceed_shipping)
proceed_shipping.click()
print("Shipping")

bankwire = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//a[contains(@class,'bankwire') and contains(.,'Pay by bank wire')]")))
driver.execute_script("arguments[0].scrollIntoView({block:'center'});", bankwire)
bankwire.click()

cnfrm=wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'button-medium') and @type='submit']")))
driver.execute_script("arguments[0].scrollIntoView({block:'center'});", cnfrm)
cnfrm.click()
print("cinfirmed order")


success_msg = wait.until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "p.alert.alert-success"))
)

assert "Your order on My Shop is complete" in success_msg.text
print("Order placed successfully ✅")








   




driver.quit()
   