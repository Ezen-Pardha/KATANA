# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_18),
    waitForObjectExists(names.resetCountersScreen_text_QLabel),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_2),
    waitForObjectExists(names.resetCountersScreen_text_QLabel_3),
    waitForObjectExists(names.resetCountersScreen_lbText_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_22),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_23)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 79, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 64, 17, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("German")
    
