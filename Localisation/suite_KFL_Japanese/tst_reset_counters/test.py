# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_17),
    waitForObjectExists(names.resetCountersScreen_text_QLabel),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_2),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_3),
    waitForObjectExists(names.resetCountersScreen_lbText_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_24),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_25)
]

    expected_strings = [
    "Settings > Reset counters",
    "Reset Counters for Total Energy and Total Laser Time.",
    "Total energy",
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 115, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel))
   
    verify_login_localization("Japanese")
    
