from pages.page_clubs import PageClubs
from pages.page_profile import PageProfile
from config.config import CLIENT_EMAIL, CLIENT_PASSWORD
from time import sleep


def test_open_app(driver):
    assert driver.current_package == "app.gymfinder.familylinck.dev"

def test_club01a_cold_start(driver):
    page_clubs = PageClubs(driver)
    assert page_clubs.page_is_opened(), \
        "   По умолчанию открылись НЕ Клубы"


def test_club01b_last_session(driver):
    page_clubs = PageClubs(driver)
    assert page_clubs.last_save_state(), \
        "   В последнем сеансе открылись НЕ События"


def test_club02a_unauthorized_favorite(driver):
    page_clubs = PageClubs(driver)
    page_profile = PageProfile(driver)
    page_clubs.page_is_opened()
    page_clubs.enter_moscow()
    page_clubs.adding_favorite_club()
    page_clubs.click_join()
    assert page_profile.is_auth_screen_displayed(), \
        "   Экран авторизации не отобразился"


def test_club02b_unauthorized_prices(driver):
    page_clubs = PageClubs(driver)
    page_profile = PageProfile(driver)
    page_clubs.page_is_opened()
    page_clubs.click_filter_btn()
    page_clubs.select_exclusive_switch()
    page_clubs.click_apply_btn()
    page_clubs.select_first_club()
    page_clubs.click_prices_tab()
    page_clubs.click_exc_offer()
    page_clubs.click_join()
    assert page_profile.is_auth_screen_displayed(), \
        "   Экран авторизации не отобразился"


def test_club05_check_all_cards_exc(driver):
    page_clubs = PageClubs(driver)

    page_clubs.page_is_opened()
    page_clubs.click_filter_btn()
    page_clubs.select_exclusive_switch()
    page_clubs.click_apply_btn()

    page_clubs.verify_all_cards_have_badge("EXCLUSIVE")


def test_club06_check_all_cards_have_kids_train(driver):
    page_clubs = PageClubs(driver)

    page_clubs.page_is_opened()
    page_clubs.click_filter_btn()
    page_clubs.select_kids_train_switch()
    page_clubs.click_apply_btn()

    page_clubs.verify_all_cards_have_kids_train()






def test_profile01_authorization_valid(driver):
    page_profile = PageProfile(driver)
    page_profile.wait_loader_disappear()
    page_profile.menu.click_profile_page()

    assert page_profile.page_is_opened(), \
        "   Страница профиля не открылась"

    page_profile.click_join_btn()
    page_profile.login(
        CLIENT_EMAIL,
        CLIENT_PASSWORD
    )

    assert page_profile.is_user_logged_in(), \
        "   Пользователь не авторизовался"