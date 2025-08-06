from selenium import webdriver

driver = webdriver.Chrome()  # Usa el chromedriver que descargaste
driver.get("https://www.google.com")
print("✅ Chrome abierto con éxito")
driver.quit()