# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_2),
    waitForObjectExists(names.settingsScreen_text_QLabel),
    waitForObjectExists(names.wdScrollArea_text_QLabel_6),
    waitForObjectExists(names.wdScrollArea_text_QLabel_5),
    waitForObjectExists(names.wdScrollArea_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_3),
    waitForObjectExists(names.wdScrollArea_text_QLabel_4),
    waitForObjectExists(names.wdScrollArea_text_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_7)
]
    
    expected_strings = [
    "Settings",
    "Choose topic for specific settings:",
    "Add/edit physicians",
    "Add/edit presets",
    "System Setup",
    "Wireless pedal",
    "Treatment logs",
    "Reset counters",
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
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 93, 38, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English") 
    
    
    
