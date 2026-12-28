# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObject(names.wdTitleBar_text_QLabel_5),
        waitForObject(names.frLeftButtons_lbText_QLabel_8),
        waitForObject(names.frLeftButtons_lbText_QLabel_9),
        waitForObject(names.frRightButtons_lbText_QLabel_6),
        waitForObject(names.frRightButtons_lbText_QLabel_7)
        
    ]

    expected_strings = [
        "Home",
        "Back",
        "My Preferences"
    ]

    validate_localization(
        objects,
        "Preset Screen",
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    
    verify_login_localization("Norwegian")
    test.fail("No localized strings found for Add/Edit, Home/Default, and Presets.")
