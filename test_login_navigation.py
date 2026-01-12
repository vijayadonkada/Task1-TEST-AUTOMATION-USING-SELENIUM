from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import time

file_path = "file:///" + os.path.abspath("index.html")

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

driver.get(file_path)

print("STEP 1: Page opened")
time.sleep(3)

# ---- LOGIN ----
email = wait.until(EC.visibility_of_element_located((By.ID, "email")))
password = driver.find_element(By.ID, "password")

email.send_keys("alex@ecotech.com")
password.send_keys("ecopass123")

print("STEP 2: Credentials entered")
time.sleep(3)

login_button = driver.find_element(By.XPATH, "//button[text()='Sign In']")
login_button.click()

print("STEP 3: Login button clicked")
time.sleep(4)

# ---- VERIFY STORE PAGE ----
store_heading = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//h3[text()='Smart Sustainable Products']"))
)

print("STEP 4: Store page displayed successfully")
time.sleep(4)

# ---- ADD TO CART ----
add_to_cart_btn = driver.find_element(By.XPATH, "//button[text()='Add to Cart']")
add_to_cart_btn.click()

print("STEP 5: Product added to cart")
time.sleep(4)

cart = driver.find_element(By.ID, "cart")
print("CART CONTENT:")
print(cart.text)

time.sleep(4)

# ---- LOGOUT ----
logout_btn = driver.find_element(By.ID, "logoutBtn")
logout_btn.click()

print("STEP 6: Logged out successfully")
time.sleep(3)

driver.quit()


