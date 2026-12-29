from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.main_page import (
    LOGIN_SIGNUP_BUTTON,
    LOGOUT_BUTTON,
    USER_AVATAR,
    USER_NAME,
)
from utils import BASE_URL, WAIT_TIMEOUT


class TestLogout:
    def test_logout_success(self, driver, registered_user):
        wait = WebDriverWait(driver, WAIT_TIMEOUT)

        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(LOGOUT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(LOGIN_SIGNUP_BUTTON))

        assert driver.find_elements(*USER_AVATAR) == []
        assert driver.find_elements(*USER_NAME) == []
        assert driver.find_element(*LOGIN_SIGNUP_BUTTON).is_displayed() == True
