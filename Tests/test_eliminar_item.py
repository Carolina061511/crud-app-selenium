from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")

# Login
driver.find_element(By.NAME, "username").send_keys("admin")
driver.find_element(By.NAME, "password").send_keys("123")
driver.find_element(By.TAG_NAME, "button").click()
time.sleep(1)

# Buscar enlace para eliminar
delete_links = driver.find_elements(By.LINK_TEXT, "Eliminar")
if delete_links:
    delete_links[0].click()
    print("✅ Se eliminó un ítem")
else:
    print("❌ No se encontró ítem para eliminar")

time.sleep(2)
driver.quit()
