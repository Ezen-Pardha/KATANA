# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObject(names.wdTitleBar_text_QLabel_6),
        waitForObject(names.frLeftButtons_lbText_QLabel_6),
        waitForObject(names.frLeftButtons_lbText_QLabel_7),
        waitForObject(names.frRightButtons_lbText_QLabel_5),
        waitForObject(names.frRightButtons_lbText_QLabel_6)
        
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 224, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 128, 8, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("No localized strings found for Add/Edit, Home/Default, and Presets.")
