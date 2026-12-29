from selenium.webdriver.common.by import By

MY_LISTINGS_TITLE = (By.XPATH, "//h1[text()='Мои объявления']")
MY_LISTING_TITLES = (
    By.XPATH,
    "//div[contains(@class, 'profilePage_listningBlock')]"
    "//div[@class='about']/h2",
)
