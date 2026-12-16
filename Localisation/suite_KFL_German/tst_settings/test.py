# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdScrollArea_text_QLabel_6),
    waitForObjectExists(names.wdScrollArea_text_QLabel_5),
    waitForObjectExists(names.wdScrollArea_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_3),
    waitForObjectExists(names.wdScrollArea_text_QLabel_4),
    waitForObjectExists(names.wdScrollArea_text_QLabel),
    waitForObjectExists(names.settingsScreen_text_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_7)
]
    
    expected_strings = [
    "Language",
    "Software Version",
    "User Event Logs",
    "Service",
    "Fiber Information",
    "System Test",
    "Chhose topic for specific settings:",
    "Back"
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
    
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    verify_login_localization("German")
    test.fail("System Test Was not found in Excel")
    
    
    
    
    
    
