# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_10),
        waitForObjectExists(names.dato_Klokkeslett_HeaderViewItem),
        waitForObjectExists(names.fiber_LOT_nummer_HeaderViewItem),
        waitForObjectExists(names.fiberst_rrelse_HeaderViewItem),
        waitForObjectExists(names.fiberanvendelse_HeaderViewItem),
        waitForObjectExists(names.total_lasertid_mm_ss_HeaderViewItem),
        waitForObjectExists(names.pulser_totalt_HeaderViewItem),
        waitForObjectExists(names.total_energi_kJ_HeaderViewItem),
        waitForObjectExists(names.pulsmodus_HeaderViewItem),
        waitForObjectExists(names.effekt_W_HeaderViewItem),
        waitForObjectExists(names.total_lasertid_mm_ss_HeaderViewItem_2),
        waitForObjectExists(names.toppeffekt_HeaderViewItem),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_14),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_15),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_9)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 156, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 90, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 26, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 41, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 84, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4), 187, 40, Qt.NoModifier, Qt.LeftButton)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)
    verify_login_localization("Norwegian")
    test.fail("Date Time and Fiber Use strings are not present in excel")
