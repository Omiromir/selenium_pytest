from selenium.webdriver.common.by import By
from utils.logger import get_logger
from utils.screenshots import take_screenshot

logger = get_logger()

def test_logout(driver):
    logger.info("Starting logout test")

    try:
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(By.ID, "react-burger-menu-btn").click()
        driver.find_element(By.ID, "logout_sidebar_link").click()

        assert "saucedemo.com" in driver.current_url
        logger.info("Logout successful")

    except Exception as e:
        logger.error(f"Logout failed: {e}")
        take_screenshot(driver, "test_logout")
        raise
