import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import os
from android.system_alerts import SystemAlerts
from config.capabilities import Capabilities
from pathlib import Path


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
apk_dir = Path(BASE_DIR) / "resources" / "app"

apk_files = list(apk_dir.glob("*.apk"))

if not apk_files:
    raise FileNotFoundError(
        f"  No APK files found in {apk_dir}."
    )

app_path = str(
    max(apk_files, key=lambda f: f.stat().st_mtime)
)

print(f"\nAPK FILE: {app_path}\n")

if os.getenv("CI") == "true":
    capabilities = dict(Capabilities.CI_CAPABILITIES)
else:
    capabilities = dict(Capabilities.EMULATOR_CAPABILITIES)

# capabilities["app"] = app_path
if os.getenv("CI") != "true":
    capabilities["app"] = app_path

capabilities_options = UiAutomator2Options().load_capabilities(capabilities)

appium_server_url = os.getenv(
    "APPIUM_URL",
    "http://localhost:4723"
)

print(f"\nAPPIUM_URL: {appium_server_url}\n")


@pytest.fixture(scope="function")
def driver():

    android_driver = webdriver.Remote(
        appium_server_url,
        options=capabilities_options
    )

    # system_alerts = SystemAlerts(android_driver)
    # system_alerts.deny_location_permission()

    yield android_driver

    if android_driver:
        android_driver.quit()
