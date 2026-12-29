from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.listing_page import (
    AUTH_REQUIRED_MODAL_TITLE,
    CATEGORY_BOOKS_OPTION,
    CATEGORY_DROPDOWN_ARROW,
    CITY_DROPDOWN_ARROW,
    CITY_KAZAN_OPTION,
    CONDITION_USED_RADIO,
    DESCRIPTION_TEXTAREA,
    NAME_INPUT,
    PRICE_INPUT,
    PUBLISH_BUTTON,
)
from locators.profile_page import MY_LISTINGS_TITLE, MY_LISTING_TITLES
from locators.main_page import PLACE_AD_BUTTON, USER_AVATAR
from utils import BASE_URL, WAIT_TIMEOUT, generate_listing_name

AUTH_REQUIRED_MESSAGE = "Чтобы разместить объявление, авторизуйтесь"
LISTING_DESCRIPTION = "Тестовое объявление для проверки публикации"
LISTING_PRICE = "1500"


class TestCreateListing:
    def test_create_listing_unauthorized(self, driver):
        wait = WebDriverWait(driver, WAIT_TIMEOUT)

        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(PLACE_AD_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AUTH_REQUIRED_MODAL_TITLE))

        modal_title = driver.find_element(*AUTH_REQUIRED_MODAL_TITLE)

        assert modal_title.is_displayed() == True
        assert modal_title.text == AUTH_REQUIRED_MESSAGE

    def test_create_listing_authorized(self, driver, registered_user):
        wait = WebDriverWait(driver, WAIT_TIMEOUT)
        listing_name = generate_listing_name()

        driver.get(BASE_URL)
        wait.until(EC.element_to_be_clickable(PLACE_AD_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(listing_name)
        driver.find_element(*DESCRIPTION_TEXTAREA).send_keys(LISTING_DESCRIPTION)
        driver.find_element(*PRICE_INPUT).send_keys(LISTING_PRICE)

        wait.until(EC.element_to_be_clickable(CATEGORY_DROPDOWN_ARROW)).click()
        wait.until(EC.element_to_be_clickable(CATEGORY_BOOKS_OPTION)).click()
        wait.until(EC.element_to_be_clickable(CITY_DROPDOWN_ARROW)).click()
        wait.until(EC.element_to_be_clickable(CITY_KAZAN_OPTION)).click()
        wait.until(EC.element_to_be_clickable(CONDITION_USED_RADIO)).click()

        wait.until(EC.element_to_be_clickable(PUBLISH_BUTTON)).click()
        wait.until(EC.url_to_be(BASE_URL))
        wait.until(EC.element_to_be_clickable(USER_AVATAR)).click()
        wait.until(EC.visibility_of_element_located(MY_LISTINGS_TITLE))
        wait.until(
            lambda d: listing_name
            in [title.text for title in d.find_elements(*MY_LISTING_TITLES)]
        )

        listing_titles = [
            title.text for title in driver.find_elements(*MY_LISTING_TITLES)
        ]

        assert listing_titles == [listing_name]
