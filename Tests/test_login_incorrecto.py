from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")

driver.find_element(By.NAME, "username").send_keys("admin")
driver.find_element(By.NAME, "password").send_keys("malclave")
driver.find_element(By.TAG_NAME, "button").click()
time.sleep(2)

if "Credenciales incorrectas" in driver.page_source:
    print("✅ Error mostrado correctamente")
else:
    print("❌ No se muestra mensaje de error")

driver.quit()
