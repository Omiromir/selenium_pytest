from selenium.webdriver.common.by import By
from utils.logger import get_logger
from utils.screenshots import take_screenshot

logger = get_logger()

def test_login_valid(driver):
    logger.info("Starting login test")

    try:
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        assert "inventory" in driver.current_url
        logger.info("Login successful")

    except Exception as e:
        logger.error(f"Login failed: {e}")
        take_screenshot(driver, "test_login_valid")
        raise
