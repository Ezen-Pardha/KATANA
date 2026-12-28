# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_14),
    waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel),
    waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_18),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_19)
]

    expected_strings = [
    "Settings > Wireless Footswitch",
    "Wireless footswitch is paired successfully!",
    "Unpair Wireless Footswitch",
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 115, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3))
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))

    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3))
    verify_login_localization("Japanese")
    test.fail("Settings > Wireless Footswitch is not present in Excel")
                        
                        
                        
