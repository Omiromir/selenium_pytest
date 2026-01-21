import os
import time

def take_screenshot(driver, test_name):
    os.makedirs("screenshots", exist_ok=True)
    filename = f"screenshots/{test_name}_{int(time.time())}.png"
    driver.save_screenshot(filename)
