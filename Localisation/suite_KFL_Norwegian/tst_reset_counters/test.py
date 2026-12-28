# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_6),
    waitForObjectExists(names.resetCountersScreen_text_QLabel),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_2),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_3),
    waitForObjectExists(names.resetCountersScreen_lbText_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_7),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_8)
]

    expected_strings = [
    "Settings > Reset Counters",
    "Reset Counters for Total Energy and Total Laser Time.",
    "Total Energy",
    "Total laser time",
    "Reset",
    "Back",
    "Home"
]

    validate_localization(
        objects,
        "ResetCounters",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Settings >> Reset counters")

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 156, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 90, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 26, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 201, 98, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Norwegian")
    
