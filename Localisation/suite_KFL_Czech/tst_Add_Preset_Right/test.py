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
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_12),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_13 ),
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 360, 108, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 81, 43, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6), 79, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 79, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 272, 12, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
    test.fail("Unable to Read Values Because Of Q _Property ")
