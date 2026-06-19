class Capabilities:

    EMULATOR_CAPABILITIES = {
        "platformName": "Android",
        "automationName": "uiautomator2",
        "deviceName": "Android Emulator",
        "appPackage": "app.gymfinder.familylinck.dev",
        "appActivity": ".MainActivity",
        # "autoGrantPermissions": True,
        "adbExecTimeout": 60000,
        "language": "en",
        "locale": "US"
    }

    DEVICE_CAPABILITIES = dict(
        platformName='Samsung Galaxy Z Flip 5',
        automationName='uiautomator2',
        deviceName='Android',
        appPackage='app.gymfinder.familylinck.dev',
        appActivity='.MainActivity',
        autoGrantPermissions=True,
        language='en',
        locale='US'
    )

    CI_CAPABILITIES = {
        **EMULATOR_CAPABILITIES,
        "ignoreHiddenApiPolicyError": True,
        "adbExecTimeout": 120000,
        "newCommandTimeout": 180
    }