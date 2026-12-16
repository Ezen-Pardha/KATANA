# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_17),
        waitForObjectExists(names.date_Time_HeaderViewItem),
        waitForObjectExists(names.fiber_Serial_Number_HeaderViewItem),
        waitForObjectExists(names.fiber_Size_HeaderViewItem),
        waitForObjectExists(names.fiber_Use_HeaderViewItem),
        waitForObjectExists(names.total_Laser_Time_mm_ss_HeaderViewItem),
        waitForObjectExists(names.total_Pulses_HeaderViewItem),
        waitForObjectExists(names.total_Energy_kJ_HeaderViewItem),
        waitForObjectExists(names.pulse_Mode_HeaderViewItem),
        waitForObjectExists(names.power_W_HeaderViewItem),
        waitForObjectExists(names.frequency_Hz_HeaderViewItem),
        waitForObjectExists(names.peak_Power_HeaderViewItem),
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
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 84, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4), 187, 40, Qt.NoModifier, Qt.LeftButton)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)
    verify_login_localization("English")
    test.fail("Date Time and Fiber Use strings are not present in excel")
