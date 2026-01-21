from selenium.webdriver.common.by import By
from utils.logger import get_logger
from utils.screenshots import take_screenshot

logger = get_logger()

def test_inventory_loaded(driver):
    logger.info("Checking inventory page")

    try:
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        items = driver.find_elements(By.CLASS_NAME, "inventory_item")
        assert len(items) > 0
        logger.info("Inventory page loaded")

    except Exception as e:
        logger.error(f"Inventory test failed: {e}")
        take_screenshot(driver, "test_inventory_loaded")
        raise
