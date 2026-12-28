# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_16),
    waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel),
    waitForObjectExists(names.wirelessPedalPairingScreen_lbAdditionalText_QLabel),
    waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_17),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_18)
]

    expected_strings = [
    "Settings > Wireless Footswitch",
    "Continue",
    "Back",
    "Home"
]
    
    validate_localization(
        objects,
        "WireLess FootSwitch",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home>>Settings>>Wireless FootSwitch")

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 111, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 57, 15, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    verify_login_localization("Czech")
    test.fail("The strings 'With button on back of wireless footswitch facing the console: Press and hold the button between 3 and 6 seconds' , 'Release the button Press Continue' , 'Settings > Wireless Footswitch' are not present in Excel")                        
