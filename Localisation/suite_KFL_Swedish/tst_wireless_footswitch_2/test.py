# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_16),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 111, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 57, 15, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 59, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 33, 10, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("Settings > Wireless Footswitch is not present in Excel")
                        
                        
                        
