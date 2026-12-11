import names
from common import *
def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_8),
        waitForObjectExists(names.presetPedalScreen_text_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_15),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_14),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel_3),
        waitForObjectExists(names.wdTitleBar_text_QLabel_7),
        waitForObjectExists(names.presetPedalScreen_lbUnit_QLabel),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_10),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel_2)
    ]

    expected_strings = [
        "Add preset",
        "Power",
        "Standard",
        "Back",
        "Home",
        "Left Pedal",
        "1/3 - Left pedal",
        "W",
        "Next",
        "Peak Power"
    ]

    validate_localization(
        objects,
        "Add> Left pedal",
        expected_strings,
        language,
        EXCEL_PATH
    )

def main():
    test.log("Home >>Preset Screen>>Default >> Add>> Left pedal")
    select_wired_footswitch()
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 360, 108, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 131, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_7), 115, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 115, 6, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English")
    test.fail("Unable to Read Values Because Of Q _Property ")
    
    
    
    
    
    
