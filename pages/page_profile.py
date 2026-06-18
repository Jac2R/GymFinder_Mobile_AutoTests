from pages.base_page import BasePage
from locators.main_screens.locators_profile import ProfileLocators


class PageProfile(BasePage):


# =============================================================================
#   ОСНОВНЫЕ ОПЕРАЦИИ СТРАНИЦЫ          |   MAIN OPERATIONS FOR PAGE
# =============================================================================


    def page_is_opened(self):
        return self.is_opened(ProfileLocators.PROFILE_SCREEN_ID)


# =============================================================================
#   ЭКРАН АВТОРИЗАЦИИ                   |   AUTHORIZATION SCREEN
# =============================================================================


    def click_join_btn(self):
        self.click(ProfileLocators.JOIN_PROFILE_BTN)


    def login(self, email, password):
        self.enter_text(ProfileLocators.AUTH_EMAIL_FIELD, email)
        self.enter_text(ProfileLocators.AUTH_PASSWORD_FIELD, password)

        self.hide_keyboard()
        self.click(ProfileLocators.LOGIN_SUBMIT_BTN)


    def is_user_logged_in(self):
        return self.is_element_visible(ProfileLocators.LOGOUT_BTN)


# =============================================================================
#   ПРОВЕРКИ                            |   CHECKS
# =============================================================================


    def is_auth_screen_displayed(self):
        return self.is_element_visible(ProfileLocators.AUTH_EMAIL_FIELD)