# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_17),
        waitForObjectExists(names.p_iv_m_r_Aika_HeaderViewItem),
        waitForObjectExists(names.kuidun_sarja_numero_HeaderViewItem),
        waitForObjectExists(names.kuidun_Koko_HeaderViewItem),
        waitForObjectExists(names.kuidun_K_ytt_HeaderViewItem),
        waitForObjectExists(names.laserin_kokonaisaika_mm_ss_HeaderViewItem),
        waitForObjectExists(names.pulssien_kokonaism_r_HeaderViewItem),
        waitForObjectExists(names.kokonaisenergia_kJ_HeaderViewItem),
        waitForObjectExists(names.pulssitila_HeaderViewItem),
        waitForObjectExists(names.teho_W_HeaderViewItem),
        waitForObjectExists(names.taajuus_Hz_HeaderViewItem),
        waitForObjectExists(names.huipputeho_HeaderViewItem),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 130, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4), 203, 25, Qt.NoModifier, Qt.LeftButton)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)
    verify_login_localization("Finnish")
    test.fail("Date Time and Fiber Use strings are not present in excel")
