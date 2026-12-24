# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12),
        waitForObjectExists(names.wdTitleBar_text_QLabel_15),
        waitForObjectExists(names.samlet_antal_impulser_HeaderViewItem),
        waitForObjectExists(names.samlet_energiniveau_kJ_HeaderViewItem),
        waitForObjectExists(names.pulstilstand_HeaderViewItem),
        waitForObjectExists(names.effekt_W_HeaderViewItem),
        waitForObjectExists(names.frekvens_Hz_HeaderViewItem),
        waitForObjectExists(names.spidseffekt_HeaderViewItem),
        waitForObjectExists(names.dato_og_Klokkesl_t_HeaderViewItem),
        waitForObjectExists(names.fiber_LOT_nummer_HeaderViewItem),
        waitForObjectExists(names.fiberst_rrelse_HeaderViewItem),
        waitForObjectExists(names.fiberbrug_HeaderViewItem),
        waitForObjectExists(names.samlet_lasertid_mm_ss_HeaderViewItem),
    ]

    expected_strings = [
        "Settings > Treatment logs",
        "Date/Time",
        "Fiber serial number:",
        "Fiber size",
        "Fiber use",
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

    verify_login_localization("Danish")
    test.fail("The strings 'Date/Time','Fiber Use' were not found in excel sheet and 'Fiber Serial Number' is incorrectly translated.")

    
