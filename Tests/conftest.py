import pytest
import os

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Ejecutar el hook original para obtener el resultado
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        # Solo si falla el test, intentamos tomar captura
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            file_name = os.path.join(screenshot_dir, f"{item.name}.png")
            driver.save_screenshot(file_name)
            print(f"\n📸 Captura guardada en {file_name}")
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

import pytest

@pytest.fixture
def driver():
    driver = webdriver.Chrome()  # o añade opciones si quieres
    yield driver
    driver.quit()
