from selenium.webdriver.common.by import By

NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
SUBMIT_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='submitPassword']")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
ERROR_FIELDS = (By.CSS_SELECTOR, "div[class*='input_inputError']")
ERROR_MESSAGE = (By.CSS_SELECTOR, "span[class*='input_span']")
