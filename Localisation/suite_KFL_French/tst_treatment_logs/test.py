# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_15),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21),
        waitForObjectExists(names.puissance_de_cr_te_HeaderViewItem),
        waitForObjectExists(names.fr_quence_Hz_HeaderViewItem),
        waitForObjectExists(names.puissance_W_HeaderViewItem),
        waitForObjectExists(names.mode_d_impulsion_HeaderViewItem),
        waitForObjectExists(names.energie_totale_kJ_HeaderViewItem),
        waitForObjectExists(names.impulsions_totales_HeaderViewItem),
        waitForObjectExists(names.date_et_Heure_HeaderViewItem),
        waitForObjectExists(names.num_ro_de_s_rie_de_la_fibre_HeaderViewItem),
        waitForObjectExists(names.taille_de_fibre_HeaderViewItem),
        waitForObjectExists(names.utilisation_De_Fibre_HeaderViewItem),
        waitForObjectExists(names.dur_e_laser_totale_mm_ss_HeaderViewItem),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11))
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

    verify_login_localization("French")
    test.fail("The strings 'Date/Time' and 'Fiber Use' were not found in excel sheet")
    
