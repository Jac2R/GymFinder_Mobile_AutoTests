from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions as EC

class SystemAlerts:
    WHILE_USING_APP = (AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_foreground_only_button")
    DONT_ALLOW = (AppiumBy.ID, "com.android.permissioncontroller:id/permission_deny_button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)


    def allow_location_permission(self):
        try:
            allow_button = self.wait.until(EC.element_to_be_clickable(self.WHILE_USING_APP))
            allow_button.click()
        except TimeoutException:
            pass


    def deny_location_permission(self):
        try:
            deny_button = self.wait.until(EC.element_to_be_clickable(self.DONT_ALLOW))
            deny_button.click()
        except TimeoutException:
            pass