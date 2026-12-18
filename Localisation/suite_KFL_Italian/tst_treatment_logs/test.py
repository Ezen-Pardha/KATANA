# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_15),
        waitForObjectExists(names.wdTitleBar_text_QLabel_15),
        waitForObjectExists(names.data_E_ora_HeaderViewItem),
        waitForObjectExists(names.numero_di_serie_della_fibra_HeaderViewItem),
        waitForObjectExists(names.dimensioni_della_Fibra_HeaderViewItem),
        waitForObjectExists(names.utilizzo_Fibra_HeaderViewItem),
        waitForObjectExists(names.tempo_totale_laser_mm_ss_HeaderViewItem),
        waitForObjectExists(names.totale_impulsi_HeaderViewItem),
        waitForObjectExists(names.energia_totale_kJ_HeaderViewItem),
        waitForObjectExists(names.potenza_W_HeaderViewItem),
        waitForObjectExists(names.frequenza_Hz_HeaderViewItem),
        waitForObjectExists(names.potenza_di_picco_HeaderViewItem),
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
        "Total laser time mm:ss",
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

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4))
    verify_login_localization("Italian")
