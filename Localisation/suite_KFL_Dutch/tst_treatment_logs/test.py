# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_15),
        waitForObjectExists(names.piekvermogen_HeaderViewItem),
        waitForObjectExists(names.frequentie_Hz_HeaderViewItem),
        waitForObjectExists(names.vermogen_W_HeaderViewItem),
        waitForObjectExists(names.pulsmodus_HeaderViewItem),
        waitForObjectExists(names.totale_energie_kJ_HeaderViewItem),
        waitForObjectExists(names.totale_pulsen_HeaderViewItem),
        waitForObjectExists(names.totale_lasertijd_mm_ss_HeaderViewItem),
        waitForObjectExists(names.fiber_Grootte_HeaderViewItem),
        waitForObjectExists(names.vezelgebruik_HeaderViewItem),
        waitForObjectExists(names.serienummer_fiber_HeaderViewItem),
        waitForObjectExists(names.datum_Tijd_HeaderViewItem),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12),
    ]

    expected_strings = [
        "Settings > Treatment logs",
        "Date/Time",
        "Fiber serial number:",
        "Fiber size",
        "Fiber usage",
        "Total laser time mm:ss",
        "Total pulses",
        "Total energy kJ",
        "Pulse mode",
        "Power W",
        "Frequency Hz",
        "Export logs",
        "Peak Power",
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4))

    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)

    verify_login_localization("Dutch")
    test.fail("The strings 'Settings > User event log' and 'Date, Time' were not found in the Excel sheet")
    
