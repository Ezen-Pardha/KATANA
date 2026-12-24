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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_3))

    test.compare(str(waitForObjectExists(names.header_text_QLabel).text), "LOGG INN")
    snooze(2)

    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton)) 
       
    test.compare(str(waitForObjectExists(names.frCenterButtons_lbMessage_QLabel).text), "Feil passkode tastet inn")
    verify_login_localization("Norwegian")

    
