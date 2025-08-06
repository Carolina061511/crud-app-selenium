from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    # Iniciar navegador
    driver = webdriver.Chrome()
    driver.get("http://127.0.0.1:5000")

    # Llenar formulario
    driver.find_element(By.NAME, "username").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("123")
    driver.find_element(By.TAG_NAME, "button").click()

    # Esperar para que cargue
    time.sleep(2)

    # Validar resultado
    assert "Bienvenido" in driver.page_source, "❌ Falló el login"

except Exception as e:
    print("❌ Error al ejecutar la prueba:", e)

finally:
    driver.quit()
