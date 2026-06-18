from appium.webdriver.common.appiumby import AppiumBy


class EventsLocators:


# =============================================================================
#   ОСНОВНАЯ СТРАНИЦА                       |   PAGE EVENTS
# =============================================================================


    EVENTS_SCREEN_XPATH = (AppiumBy.ACCESSIBILITY_ID, 'events_screen')


# =============================================================================
#   СОБЫТИЯ: НАВИГАЦИОННАЯ ПАНЕЛЬ           |   EVENTS: NAVIGATION BAR
# =============================================================================


    SEARCH_EVENTS_XPATH = (AppiumBy.XPATH, '//android.widget.EditText[contains(@text, "Поиск событий")]')


