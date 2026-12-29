from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.login_page import EMAIL_INPUT, LOGIN_BUTTON, PASSWORD_INPUT
from locators.main_page import (
    HOME_SEARCH_INPUT,
    LOGIN_SIGNUP_BUTTON,
    USER_AVATAR,
    USER_NAME,
)
from utils import BASE_URL, WAIT_TIMEOUT


class TestLogin:
    def test_login_success(self, driver, logged_out_user):
        wait = WebDriverWait(driver, WAIT_TIMEOUT)

        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(LOGIN_SIGNUP_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(
            logged_out_user["email"]
        )
        driver.find_element(*PASSWORD_INPUT).send_keys(logged_out_user["password"])
        wait.until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(USER_AVATAR))

        assert driver.find_element(*HOME_SEARCH_INPUT).is_displayed() == True
        assert driver.find_element(*USER_AVATAR).is_displayed() == True
        assert driver.find_element(*USER_NAME).text.rstrip(".") == "User"
