# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_15),
        waitForObjectExists(names.o_HeaderViewItem),
        waitForObjectExists(names.o_HeaderViewItem_2),
        waitForObjectExists(names.o_HeaderViewItem_3),
        waitForObjectExists(names.o_HeaderViewItem_4),
        waitForObjectExists(names.o_HeaderViewItem_5),
        waitForObjectExists(names.o_kJ_HeaderViewItem),
        waitForObjectExists(names.o_HeaderViewItem_5),
        waitForObjectExists(names.o_HeaderViewItem_6),
        waitForObjectExists(names.o_W_HeaderViewItem),
        waitForObjectExists(names.o_Hz_HeaderViewItem),
        waitForObjectExists(names.o_HeaderViewItem_7),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12)
    ]

    expected_strings = [
        "Settings > Treatment logs",
        "Date/Time",
        "Fiber serial number:",
        "Fiber size",
        "Fiber usage",
        "Total laser time",
        "Total pulses",
        "Total energy kJ",
        "Pulse mode",
        "Power W",
        "Frequency Hz",
        "Export logs",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Treatment Logs",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home>>Settings>TreatmentLogs")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4))
    verify_login_localization("Japanese")
    test.fail("Date Time and Fiber Use strings are not present in excel")
