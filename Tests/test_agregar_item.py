from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_agregar_item(driver):
    driver.get("http://127.0.0.1:5000")

    # Login
    driver.find_element(By.NAME, "username").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("123")
    driver.find_element(By.TAG_NAME, "button").click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "name"))
    )

    # Agregar ítem
    driver.find_element(By.NAME, "name").send_keys("Tarea 4 item")
    driver.find_element(By.TAG_NAME, "form").submit()

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.TAG_NAME, "body"), "Tarea 4 item")
    )
    
    assert "Tarea 4 item" in driver.page_source
