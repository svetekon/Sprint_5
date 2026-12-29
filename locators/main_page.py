from selenium.webdriver.common.by import By

LOGIN_SIGNUP_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
PLACE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
HOME_SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Я хочу купить...']")
