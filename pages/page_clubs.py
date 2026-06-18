from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from pages.base_page import BasePage
from locators.main_screens.locators_clubs import ClubLocators
from locators.main_screens.clubs.locators_club_card import ClubCardLocators
from locators.main_screens.locators_events import EventsLocators


class PageClubs(BasePage):


# =============================================================================
#   ОСНОВНЫЕ ОПЕРАЦИИ СТРАНИЦЫ          |   MAIN OPERATIONS FOR PAGE
# =============================================================================


    def page_is_opened(self):
        return self.is_opened(ClubLocators.CLUBS_SCREEN_XPATH)


    def last_save_state(self):
        self.wait_loader_disappear()
        self.menu.click_events_page()
        self.background_app(2.5)
        return self.is_element_visible(EventsLocators.EVENTS_SCREEN_XPATH)


# =============================================================================
#   НАВИГАЦИОННАЯ ПАНЕЛЬ                |   NAVIGATION BAR
# =============================================================================


    def enter_moscow(self):
        self.search_city('Москва')


    def click_filter_btn(self):
        self.click(ClubLocators.FILTER_BTN)


# -----------------------------------------------------------------------------
#       Фильтры                         |       Filters
# -----------------------------------------------------------------------------


    def select_exclusive_switch(self):
        self.click(ClubLocators.EXCLUSIVE_SWITCH)


    def select_kids_train_switch(self):
        self.click(ClubLocators.KIDS_TRAIN_SWITCH)


    def click_apply_btn(self):
        apply_btn = self.wait.until(EC.presence_of_element_located(ClubLocators.APPLY_BTN))
        location = apply_btn.location
        size = apply_btn.size

        x = int(location['x'] + size['width'] / 2)
        y = int(location['y'] + size['height'] * 0.3)

        actions = ActionBuilder(
            self.driver,
            mouse=PointerInput("touch", "finger")
        )

        actions.pointer_action.move_to_location(x, y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(0.1)
        actions.pointer_action.release()

        try:
            actions.perform()
        except Exception as e:
            print(f'    Apply button tap failed: {e}')

        try:
            self.wait.until_not(EC.visibility_of_element_located(ClubLocators.FILTERS_HEADER))
        except TimeoutException:
            #   Временный воркэраунд потому что кнопка Применить  |   TEMP workaround because Apply button
            #   перекрыта навигационной панелью Android           |   is overlapped by Android navigation bar
            self.driver.back()


# =============================================================================
#   КАТАЛОГ КАРТОЧЕК                    |   CARDS LIST
# =============================================================================


    def select_first_club(self):
        self.click(ClubLocators.FIRST_CARD)


    def get_club_name(self, card):
        texts = card.find_elements(
            AppiumBy.CLASS_NAME,
            "android.widget.TextView"
        )
        if len(texts) < 2:
            return None
        for txt in texts:
            value = txt.text.strip()
            if not value:
                continue
            # Мусорные элементы
            if value in {
                "EXCLUSIVE",
                "Нет фото",
                "ПРОВЕРЕНО",
                "Отзывы",
                "-",
                "󰆥",
                "",
                "",
                "",
                ""
            }:
                continue
            if value.lower().startswith("нет"):
                continue
            # Расстояние
            if "км" in value:
                continue
            # Адрес
            if "Москва" in value and "," in value:
                continue
            if not any(ch.isalnum() for ch in value):
                continue
            if len(value) < 3:
                continue
            if value.upper() in {"КАРТА", "СПИСОК", "РАДИУС (КМ)", "ДИСЦИПЛИНЫ"}:
                continue
            return value
        return None


    def get_visible_cards(self):
        return self.get_all_elements(ClubLocators.VISIBLE_CARDS)


    def get_last_visible_card_name(self):
        cards = self.get_visible_cards()
        for card in reversed(cards):
            name = self.get_club_name(card)
            if name:
                return name
        return None


    def open_club_card(self, card):
        card.click()
        self.wait_for_animation()


    def adding_favorite_club(self):
        self.click(ClubLocators.FAVORITE_BTN)


# -----------------------------------------------------------------------------
#       Pop-up Авторизации              |       Pop-up Authorization
# -----------------------------------------------------------------------------


    def click_join(self):
        self.visibility_of_element(ClubLocators.JOIN_BTN)
        self.click(ClubLocators.JOIN_BTN)


# -----------------------------------------------------------------------------
#       Экран карточки                  |       Card Details
# -----------------------------------------------------------------------------


    def open_schedule_tab(self):
        self.click(ClubCardLocators.TAB_SCHEDULE)


    def get_day_tab(self, day: str):
        return self.wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH, f'//android.view.ViewGroup[@content-desc="{day}"]')
            )
        )


    def click_prices_tab(self):
        self.click(ClubCardLocators.PRICES_TAB)


    def click_exc_offer(self):
        self.click(ClubCardLocators.EXC_OFFER_BTN)


# =============================================================================
#   ПРОВЕРКИ                            |   CHECKS
# =============================================================================


    def is_real_club_card(self, card):
        try:
            desc = card.get_attribute("content-desc")
        except Exception:
            return False
        if not desc:
            return False
            # Кнопка Избранного
        if desc.strip() == "":
            return False
        return True


    def card_has_badge(self, card, badge_text: str) -> bool:
        return bool(
            card.find_elements(
                AppiumBy.XPATH,
                f'.//android.widget.TextView[@text="{badge_text}"]'
            )
        )


    def verify_all_cards_have_badge(self, badge_text: str):
        checked_clubs = set()
        cards_without_badge = []
        last_seen_card = None
        print('\n')
        while True:
            cards = self.get_visible_cards()
            for card in cards:
                if not self.is_real_club_card(card):
                    continue

                club_name = self.get_club_name(card)

                if not club_name or club_name in checked_clubs:
                    continue

                checked_clubs.add(club_name)
                if not self.card_has_badge(card, badge_text):
                    cards_without_badge.append(club_name)

                print(f'  Проверен клуб: {club_name}')

            current_last_card = self.get_last_visible_card_name()

            if current_last_card == last_seen_card:
                print("\n  Достигнут конец списка клубов\n")
                break

            last_seen_card = current_last_card
            self.swipe_up()

        assert not cards_without_badge, (
                f'  Найдены Карточки без шильдика "{badge_text}":\n'
                + "\n".join(cards_without_badge)
        )


    def day_has_kids_training(self) -> bool:
        #   Проверяет текущий день расписания
        return bool(
            self.driver.find_elements(*ClubCardLocators.KIDS_BADGE)
        )


    def schedule_has_kids_trainings(self) -> bool:
        #   Возвращает True, если хотя бы в одном дне недели
        #   есть детская тренировка

        for day in ClubCardLocators.DAYS_OF_WEEK:
            print(f"    Проверяем день: {day}")

            day_tab = self.get_day_tab(day)
            day_tab.click()
            self.wait_for_animation()

            self.swipe_schedule_up()
            if self.day_has_kids_training():
                print(f"    ✔ Найдена детская тренировка в {day}")
                return True

        print("    ✘ Детских тренировок за неделю не найдено")
        return False


    # ----- Проверка Детских тренировок | Kids Trainings -----
    def verify_all_cards_have_kids_train(self):
        checked_clubs = set()
        clubs_without_kids = []
        last_seen_card = None
        print('\n')
        while True:
            cards = self.get_visible_cards()

            for card in cards:
                if not self.is_real_club_card(card):
                    continue

                club_name = self.get_club_name(card)

                if not club_name or club_name in checked_clubs:
                    continue

                checked_clubs.add(club_name)

                print(f"\n  Проверяем клуб: {club_name}")

                self.open_club_card(card)
                self.swipe_card_up()
                self.open_schedule_tab()

                has_kids = self.schedule_has_kids_trainings()
                if not has_kids:
                    clubs_without_kids.append(club_name)

                self.go_back()

            current_last_card = self.get_last_visible_card_name()

            if current_last_card == last_seen_card:
                print("\n  Достигнут конец списка клубов\n")
                break

            last_seen_card = current_last_card
            self.swipe_up()

        assert not clubs_without_kids, (
                "  Найдены Клубы без детских тренировок в расписании:\n"
                + "\n".join(clubs_without_kids)
        )

