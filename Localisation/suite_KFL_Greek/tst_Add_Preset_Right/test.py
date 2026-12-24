import names
from common import *
def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_9),
        waitForObjectExists(names.presetPedalScreen_text_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbUnit_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel),
        waitForObjectExists(names.presetPedalScreen_lbText_QLabel_3),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_10),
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 360, 108, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 131, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_9), 99, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 99, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 177, 28, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece")
    test.fail("Unable to Read Values Because Of Q _Property ")
