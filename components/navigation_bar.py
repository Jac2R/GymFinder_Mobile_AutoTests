from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.main_locators.locators_menu import MenuLocators


class NavigationBar:


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)


    def click_events_page(self):
        self.wait.until(
            EC.element_to_be_clickable(MenuLocators.MENU_EVENTS_BTN)
        ).click()


    def click_profile_page(self):
        self.wait.until(
            EC.element_to_be_clickable(MenuLocators.MENU_PROFILE_BTN)
        ).click()