# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.header_text_QLabel),
        waitForObjectExists(names.frCenterButtons_lbMessage_QLabel)
        
    ]

    expected_strings = [
        "LOGIN",
        "Incorrect passcode entered"

    ]

    validate_localization(
        objects,
        "Login Screen",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7), 112, 42, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_3), 71, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.header_text_QLabel), 38, 16, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleRight_NumpadButton))
    mouseClick(waitForObject(names.frCenterButtons_lbMessage_QLabel), 184, 55, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese")
