from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.main_page import (
    HOME_SEARCH_INPUT,
    LOGIN_SIGNUP_BUTTON,
    USER_AVATAR,
    USER_NAME,
)
from locators.registration_page import (
    CREATE_ACCOUNT_BUTTON,
    EMAIL_INPUT,
    ERROR_FIELDS,
    ERROR_MESSAGE,
    NO_ACCOUNT_BUTTON,
    PASSWORD_INPUT,
    SUBMIT_PASSWORD_INPUT,
)
from utils import (
    BASE_URL,
    DEFAULT_PASSWORD,
    WAIT_TIMEOUT,
    generate_email,
)

ERROR_BORDER_COLOR = "rgb(255, 105, 114)"
INVALID_EMAIL = "invalid_email"


class TestRegistration:
    def test_registration_success(self, driver):
        wait = WebDriverWait(driver, WAIT_TIMEOUT)
        email = generate_email()

        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(LOGIN_SIGNUP_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(DEFAULT_PASSWORD)
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(DEFAULT_PASSWORD)
        wait.until(EC.element_to_be_clickable(CREATE_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(USER_AVATAR))

        assert driver.find_element(*HOME_SEARCH_INPUT).is_displayed() == True
        assert driver.find_element(*USER_AVATAR).is_displayed() == True
        assert driver.find_element(*USER_NAME).text.rstrip(".") == "User"

    def test_registration_with_invalid_email(self, driver):
        wait = WebDriverWait(driver, WAIT_TIMEOUT)

        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(LOGIN_SIGNUP_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(INVALID_EMAIL)
        driver.find_element(*PASSWORD_INPUT).send_keys(DEFAULT_PASSWORD)
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(DEFAULT_PASSWORD)
        wait.until(EC.element_to_be_clickable(CREATE_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(ERROR_MESSAGE))

        error_fields = driver.find_elements(*ERROR_FIELDS)
        error_border_colors = [
            field.value_of_css_property("border-color") for field in error_fields
        ]

        assert len(error_fields) == 3
        assert error_border_colors == [ERROR_BORDER_COLOR] * 3
        assert driver.find_element(*ERROR_MESSAGE).text == "Ошибка"

    def test_registration_existing_user(self, driver, logged_out_user):
        wait = WebDriverWait(driver, WAIT_TIMEOUT)

        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(LOGIN_SIGNUP_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(
            logged_out_user["email"]
        )
        driver.find_element(*PASSWORD_INPUT).send_keys(logged_out_user["password"])
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(logged_out_user["password"])
        wait.until(EC.element_to_be_clickable(CREATE_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(ERROR_MESSAGE))

        error_fields = driver.find_elements(*ERROR_FIELDS)
        error_border_colors = [
            field.value_of_css_property("border-color") for field in error_fields
        ]

        assert len(error_fields) == 3
        assert error_border_colors == [ERROR_BORDER_COLOR] * 3
        assert driver.find_element(*ERROR_MESSAGE).text == "Ошибка"
