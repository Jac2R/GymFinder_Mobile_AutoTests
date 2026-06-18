from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import TimeoutException, WebDriverException
from locators.main_locators.base_locators import BaseLocators
from locators.main_screens.locators_clubs import ClubLocators
from components.navigation_bar import NavigationBar
import time


class BasePage:

    ANIMATION_DELAY = 0.5


# =============================================================================
#   ОЖИДАНИЯ                            |   DELAYS
# =============================================================================


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 30)

        self.menu = NavigationBar(driver)


    def wait_for_animation(self):
        time.sleep(self.ANIMATION_DELAY)


    def wait_loader_disappear(self):
        self.wait.until_not(
            EC.presence_of_element_located(BaseLocators.LOADER_XPATH)
        )


    def background_app(self, seconds):
        self.driver.background_app(seconds)


    def wait_element_disappear(self, locator):
        self.wait.until(EC.staleness_of(locator))


# =============================================================================
#   ПРОВЕРКИ                            |   CHECKS
# =============================================================================


    def is_element_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False


    def visibility_of_element(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element
        except TimeoutException:
            return False


    def is_opened(self, locator):
        self.wait_loader_disappear()
        return self.is_element_visible(locator)


# =============================================================================
#   ДЕЙСТВИЯ                            |   ACTIONS
# =============================================================================


    def get_all_elements(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))


    def click(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()


    def clear(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).clear()


    def enter_text(self, locator, text):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        element.clear()
        element.send_keys(text)


    def hide_keyboard(self):
        try:
            self.driver.hide_keyboard()
        except WebDriverException:
            pass


    def perform_search(self):
        self.driver.execute_script(
            "mobile: performEditorAction",
            {"action": "search"}
        )


    def search_city(self, city):
        first_card = self.get_first_club_card()
        try:
            self.enter_text(ClubLocators.SEARCH_BAR_EMPTY, city)
            self.perform_search()
            self.hide_keyboard()
            self.wait_loader_disappear()
            self.wait_element_disappear(first_card)
        except TimeoutException:
            print('     Поле ввода адреса не найдено')
            return False


    def get_first_club_card(self):
        first_club_card = self.wait.until(EC.visibility_of_element_located(ClubLocators.FIRST_CARD))
        return first_club_card


# =============================================================================
#   ДЕЙСТВИЯ С МОБИЛКОЙ                 |   MOBILE ACTIONS
# =============================================================================


    def swipe_up(self):
        size = self.driver.get_window_size()
        x = size["width"] // 2

        start_y = int(size["height"] * 0.65)
        end_y   = int(size["height"] * 0.35)

        self.driver.swipe(x, start_y, x, end_y, 600)


    def swipe_card_up(self):
        size = self.driver.get_window_size()
        x = size["width"] // 2

        start_y = int(size["height"] * 0.65)
        end_y = int(size["height"] * 0.35)

        self.driver.swipe(x, start_y, x, end_y, 500)


    def swipe_schedule_up(self):
        size = self.driver.get_window_size()
        x = size["width"] // 2

        start_y = int(size["height"] * 0.70)
        end_y = int(size["height"] * 0.40)

        self.driver.swipe(x, start_y, x, end_y, 400)


    def go_back(self):
        self.driver.back()
        self.wait_for_animation()