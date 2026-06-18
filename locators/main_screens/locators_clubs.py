from appium.webdriver.common.appiumby import AppiumBy


class ClubLocators:


# =============================================================================
#   ОСНОВНАЯ СТРАНИЦА                      |   PAGE CLUBS
# =============================================================================


    CLUBS_SCREEN_XPATH = (AppiumBy.ACCESSIBILITY_ID, 'clubs_screen')


# =============================================================================
#   КЛУБЫ: НАВИГАЦИОННАЯ ПАНЕЛЬ             |   CLUBS: NAVIGATION BAR
# =============================================================================


    SEARCH_GYM_ID = (AppiumBy.XPATH,
                     '//android.widget.EditText[contains(@text, "Поиск зала")'
                     'or contains(@hint, "Поиск зала")]'
                     )
    MAP_LIST_SELECTOR_ID = (AppiumBy.ACCESSIBILITY_ID, "Карта")
    SEARCH_BAR_EMPTY = (AppiumBy.XPATH, '//android.widget.EditText[@text="Введите Ваш адрес"]')
    SEARCH_BTN = (AppiumBy.ACCESSIBILITY_ID, '')
    FILTER_BTN = (AppiumBy.XPATH,
                  '//android.widget.EditText[@text="Поиск зала..."]'
                  '/following-sibling::android.view.ViewGroup[@content-desc=""]'
                  )


# -----------------------------------------------------------------------------
#       Фильтры                         |       Filters
# -----------------------------------------------------------------------------


    FILTERS_HEADER = (AppiumBy.XPATH, '//android.widget.TextView[@text="Фильтры"]')

    EXCLUSIVE_SWITCH = (AppiumBy.XPATH,
                        '//android.widget.TextView[@text="Эксклюзив GymFinder"]'
                        '/following-sibling::android.widget.Switch'
                        )
    KIDS_TRAIN_SWITCH = (AppiumBy.XPATH,
                         '//android.widget.TextView[@text="Детские тренировки"]'
                         '/following-sibling::android.widget.Switch'
                         )
    APPLY_BTN = (AppiumBy.ACCESSIBILITY_ID, 'Применить')


# =============================================================================
#   КАТАЛОГ КАРТОЧЕК                    |   CARDS LIST
# =============================================================================


    # FIRST_CARD = (AppiumBy.XPATH, '(//android.widget.HorizontalScrollView)[1]')
    FIRST_CARD = (AppiumBy.XPATH, '(//*[@resource-id="clubs_screen"]/../android.widget.ScrollView/'
    'android.view.ViewGroup/android.view.ViewGroup)[1]')
    VISIBLE_CARDS = (AppiumBy.XPATH,
        '//*[@resource-id="clubs_screen"]/../android.widget.ScrollView/'
        'android.view.ViewGroup/android.view.ViewGroup'
    )

    CLUB_CARD_DDX = (AppiumBy.XPATH, '//android.view.ViewGroup[contains(@content-desc,"DDX Ясенево")]')
    # FAVORITE_BTN = (AppiumBy.XPATH, '((//android.widget.HorizontalScrollView)[1]'
    #                                 '/following-sibling::android.view.ViewGroup)[1]')
    FAVORITE_BTN = (AppiumBy.XPATH, '(//android.view.ViewGroup[@content-desc=""])[1]')



# =============================================================================
#   POP-UP АВТОРИЗАЦИИ                  |   POP-UP FOR AUTHORIZATION
# =============================================================================


    JOIN_BTN = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Войти"]')


