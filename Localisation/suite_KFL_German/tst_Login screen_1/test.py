# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.frCenterButtons_lbMessage_QLabel)
]

    expected_strings = [
    "Incorrect passcode entered"
]
    
    validate_localization(
        objects,
        "Invalid Passcode",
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
    
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_4))
    snooze(5)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleMiddle_NumpadButton))
    test.compare(str(waitForObjectExists(names.frCenterButtons_lbMessage_QLabel).text), "Falscher Zugangscode eingegeben")
    
    verify_login_localization("German")

    
