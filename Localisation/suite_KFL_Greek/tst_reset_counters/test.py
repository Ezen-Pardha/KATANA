# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_19),
    waitForObjectExists(names.resetCountersScreen_text_QLabel),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_2),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_3),
    waitForObjectExists(names.resetCountersScreen_lbText_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_24),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_25)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 79, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece")
    
