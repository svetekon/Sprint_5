import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.main_page import (
    LOGIN_SIGNUP_BUTTON,
    LOGOUT_BUTTON,
    USER_AVATAR,
)
from locators.registration_page import (
    CREATE_ACCOUNT_BUTTON,
    EMAIL_INPUT,
    NO_ACCOUNT_BUTTON,
    PASSWORD_INPUT,
    SUBMIT_PASSWORD_INPUT,
)
from utils import BASE_URL, DEFAULT_PASSWORD, WAIT_TIMEOUT, generate_email


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()


@pytest.fixture
def registered_user(driver):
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

    return {"email": email, "password": DEFAULT_PASSWORD}


@pytest.fixture
def logged_out_user(driver, registered_user):
    wait = WebDriverWait(driver, WAIT_TIMEOUT)

    wait.until(EC.element_to_be_clickable(LOGOUT_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(LOGIN_SIGNUP_BUTTON))

    return registered_user
