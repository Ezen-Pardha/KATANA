import names
from common import *
def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_8),
        waitForObjectExists(names.presetPedalScreen_text_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_10),
        waitForObjectExists(names.presetPedalScreen_lbUnit_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel_3),
        waitForObjectExists(names.wdTitleBar_text_QLabel_7),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_15),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_14), 
        
    ]

    expected_strings = [
        "2/3 - Right pedal",
        "Power",
        "W",
        "Standard",
        "Right Pedal",
        "Next",
        "Add preset",
        "Home",
        "Back"
    ]

    validate_localization(
        objects,
        "Add> Right pedal",
        expected_strings,
        language,
        EXCEL_PATH
    )

def main():
    test.log("Home >>Preset Screen>>Default >> Add>> Left pedal")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5))
    
    verify_login_localization("Norwegian")
    test.fail("Unable to Read Values Because Of Q _Property ")
    
    
    
    
    
    
