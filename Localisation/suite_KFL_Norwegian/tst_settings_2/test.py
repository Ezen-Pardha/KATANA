# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.settingsScreen_text_QLabel),
    waitForObjectExists(names.wdScrollArea_text_QLabel_6),
    waitForObjectExists(names.wdScrollArea_text_QLabel_5),
    waitForObjectExists(names.wdScrollArea_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_3),
    waitForObjectExists(names.wdScrollArea_text_QLabel_4),
    waitForObjectExists(names.wdScrollArea_text_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_10)
]
    
    expected_strings = [
    "Choose topic for specific settings:",
    "Language",
    "Software version",
    "User event logs",
    "Service",
    "Fiber information",
    "System test",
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
    test.log("Home>>Settings")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 156, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 90, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 26, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    verify_login_localization("Norwegian") 
    test.fail("System test isn't present In Excel Sheet")
