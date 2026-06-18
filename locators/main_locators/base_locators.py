from appium.webdriver.common.appiumby import AppiumBy


class BaseLocators:


# =============================================================================
#   ОСНОВНЫЕ ЭЛЕМЕНТЫ ПРИЛОЖЕНИЯ        |   MAIN ELEMENTS OF APP
# =============================================================================


    LOADER_XPATH = (AppiumBy.XPATH, '//android.widget.TextView[contains(@text, "Загрузка")]')



