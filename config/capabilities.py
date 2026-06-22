class Capabilities:

    EMULATOR_CAPABILITIES = {
        "platformName": "Android",
        "automationName": "uiautomator2",
        "deviceName": "Android Emulator",
        "appPackage": "app.gymfinder.familylinck.dev",
        "appActivity": ".MainActivity",
        # "autoGrantPermissions": True,
        "ignoreHiddenApiPolicyError": True,
        "appWaitActivity": "*",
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
        "platformName": "Android",
        "automationName": "uiautomator2",
        "deviceName": "Android Emulator",
        "appPackage": "app.gymfinder.familylinck.dev",
        "autoGrantPermissions": True,
        "appActivity": ".MainActivity",
        "appWaitActivity": "*",
        "ignoreHiddenApiPolicyError": True,
        "adbExecTimeout": 600000,
        "androidInstallTimeout": 300000,
        "uiautomator2ServerInstallTimeout": 300000,

        "language": "en",
        "locale": "US"
    }