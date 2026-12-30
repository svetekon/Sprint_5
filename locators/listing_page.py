from selenium.webdriver.common.by import By

AUTH_REQUIRED_MODAL_TITLE = (
    By.XPATH,
    "//h1[text()='Чтобы разместить объявление, авторизуйтесь']",
)
NAME_INPUT = (By.CSS_SELECTOR, "input[name='name']")
DESCRIPTION_TEXTAREA = (By.CSS_SELECTOR, "textarea[name='description']")
PRICE_INPUT = (By.CSS_SELECTOR, "input[name='price']")
CATEGORY_DROPDOWN_ARROW = (
    By.XPATH,
    "//input[@name='category']/following-sibling::button",
)
CATEGORY_BOOKS_OPTION = (
    By.XPATH,
    "//div[contains(@class, 'dropDownMenu_options')]"
    "//button[.//span[text()='Книги']]",
)
CITY_DROPDOWN_ARROW = (By.XPATH, "//input[@name='city']/following-sibling::button")
CITY_KAZAN_OPTION = (
    By.XPATH,
    "//div[contains(@class, 'dropDownMenu_options')]"
    "//button[.//span[text()='Казань']]",
)
CONDITION_USED_RADIO = (
    By.XPATH,
    "//input[@name='condition' and @value='Б/У']/following-sibling::div",
)
PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
