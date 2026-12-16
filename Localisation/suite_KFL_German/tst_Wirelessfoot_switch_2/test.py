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
        "Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3))
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))

    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3))

    verify_login_localization("German")
    test.fail("Settings>> WirelessfootSwitch was not present in excel.")
    
    
    
    
    
    
