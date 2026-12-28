# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_17),
        waitForObjectExists(names.o_HeaderViewItem),
        waitForObjectExists(names.o_HeaderViewItem_2),
        waitForObjectExists(names.o_HeaderViewItem_3),
        waitForObjectExists(names.fiber_Use_HeaderViewItem),
        waitForObjectExists(names.o_mm_ss_HeaderViewItem),
        waitForObjectExists(names.o_HeaderViewItem_4),
        waitForObjectExists(names.o_kJ_HeaderViewItem),
        waitForObjectExists(names.o_HeaderViewItem_5),
        waitForObjectExists(names.o_W_HeaderViewItem),
        waitForObjectExists(names.o_Hz_HeaderViewItem),
        waitForObjectExists(names.o_HeaderViewItem_6),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_14)
    ]

    expected_strings = [
        "Settings > Treatment Logs",
        # "Date Time",
        "Fiber Serial Number",
        "Fiber Size",
        "Fiber Use",
        "Total Laser Time",
        "Total Pulses",
        "Total Energy",
        "Pulse Mode",
        "Power W",
        "Frequency Hz",
        "Peak Power",
        "Back",
        "Home",
        "Export Logs"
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 84, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4), 187, 40, Qt.NoModifier, Qt.LeftButton)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)
    verify_login_localization("Greece")
    test.fail("Date Time and Fiber Use strings are not present in excel")
