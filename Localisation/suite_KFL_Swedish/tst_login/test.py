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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_4), 91, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.header_text_QLabel), 68, 23, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleRight_NumpadButton))
    mouseClick(waitForObject(names.frCenterButtons_lbMessage_QLabel), 83, 58, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
