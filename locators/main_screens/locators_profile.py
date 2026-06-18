from appium.webdriver.common.appiumby import AppiumBy


class ProfileLocators:


# =============================================================================
#   ОСНОВНАЯ СТРАНИЦА                       |   PAGE PROFILE
# =============================================================================


    PROFILE_SCREEN_ID = (AppiumBy.ACCESSIBILITY_ID, 'profile_screen')

    JOIN_PROFILE_BTN = (AppiumBy.XPATH, '//android.view.ViewGroup[contains(@content-desc, ", ВОЙТИ")]')

    LOGIN_SUBMIT_BTN = (AppiumBy.ACCESSIBILITY_ID, 'Войти')

    LOGOUT_BTN = (AppiumBy.XPATH, '//android.widget.TextView[@text="Выйти из аккаунта"]')


# -----------------------------------------------------------------------------
#       Экран Авторизации                   |       Authorization Tab
# -----------------------------------------------------------------------------


    AUTH_EMAIL_FIELD = (AppiumBy.XPATH, '//android.widget.EditText[@hint="Email"]')
    AUTH_PASSWORD_FIELD = (AppiumBy.XPATH, '//android.widget.EditText[@hint="Пароль"]')
