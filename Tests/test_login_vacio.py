from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")

driver.find_element(By.TAG_NAME, "button").click()
time.sleep(2)

print("✅ Prueba enviada sin llenar campos. Verifica validación manualmente.")
driver.quit()
