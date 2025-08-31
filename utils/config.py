import logging


desired_caps = {
    "android": {
        "platformName": "Android",
        "deviceName": "Sun\'s S10",
        "automationName": "UiAutomator2",
        "udid":"RZ8M22V3FEB",
        "appPackage":"com.mumzworld.android",
        "appActivity":"com.mumzworld.android.MainActivity"
    },
    "ios": {
        "platformName": "iOS",
        "deviceName": "iPhone Simulator",
        "automationName": "XCUITest"
    }
}

# Logger setup
logging.basicConfig(
    format='%(asctime)s %(levelname)s: %(message)s',
    level=logging.INFO
)
logger = logging.getLogger("mumzworld")
