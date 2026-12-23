# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_17),
        waitForObjectExists(names.datum_as_HeaderViewItem),
        waitForObjectExists(names.s_riov_slo_vl_kna_HeaderViewItem),
        waitForObjectExists(names.velikost_Vl_kna_HeaderViewItem),
        waitForObjectExists(names.pou_it_Vl_kna_HeaderViewItem),
        waitForObjectExists(names.celkov_doba_laserov_ho_z_en_mm_ss_HeaderViewItem),
        waitForObjectExists(names.celkov_po_et_pulz_HeaderViewItem),
        waitForObjectExists(names.celkov_energie_kJ_HeaderViewItem),
        waitForObjectExists(names.pulzn_re_im_HeaderViewItem),
        waitForObjectExists(names.v_kon_W_HeaderViewItem),
        waitForObjectExists(names.frekvence_Hz_HeaderViewItem),
        waitForObjectExists(names.o_pi_kov_v_kon_HeaderViewItem),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_19),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_13)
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 84, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4), 187, 40, Qt.NoModifier, Qt.LeftButton)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)
    verify_login_localization("Czech")
    test.fail("Date Time and Fiber Use strings are not present in excel")
