# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_16),
        waitForObjectExists(names.datum_Uhrzeit_HeaderViewItem),
        waitForObjectExists(names.seriennummer_der_Faser_HeaderViewItem),
        waitForObjectExists(names.fasergr_e_HeaderViewItem),
        waitForObjectExists(names.fasernutzung_HeaderViewItem),
        waitForObjectExists(names.laserzeit_gesamt_mm_ss_HeaderViewItem),
        waitForObjectExists(names.impulse_gesamt_HeaderViewItem),
        waitForObjectExists(names.energie_gesamt_kJ_HeaderViewItem),
        waitForObjectExists(names.impulsmodus_HeaderViewItem),
        waitForObjectExists(names.leistung_W_HeaderViewItem),
        waitForObjectExists(names.frequenz_Hz_HeaderViewItem),
        waitForObjectExists(names.spitzenleistung_HeaderViewItem),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_18),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_19),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_16)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 84, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4), 187, 40, Qt.NoModifier, Qt.LeftButton)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)

    verify_login_localization("German")
    test.fail("Date Time and Fiber Use strings are not present in excel")
