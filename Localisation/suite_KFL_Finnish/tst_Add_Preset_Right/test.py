import names
from common import *
def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_9),
        waitForObjectExists(names.presetPedalScreen_text_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbUnit_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel_3),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_9),
        waitForObjectExists(names.wdTitleBar_text_QLabel_10),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_14),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_15 ),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel_2)
        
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
        "Back",
        "Peak Power"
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 360, 108, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 131, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 82, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 57, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 236, 19, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish")
    test.fail("Unable to Read Values Because Of Q _Property ") 
