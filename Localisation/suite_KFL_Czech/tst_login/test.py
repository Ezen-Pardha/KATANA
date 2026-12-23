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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5), 111, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_4), 95, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.header_text_QLabel), 101, 17, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.numpad_pbTopLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbTopMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbTopRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    mouseClick(waitForObject(names.frCenterButtons_lbMessage_QLabel), 63, 47, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
