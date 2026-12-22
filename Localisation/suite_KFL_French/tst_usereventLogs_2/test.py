# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_21),
        waitForObjectExists(names.date_et_Heure_HeaderViewItem_2),
        waitForObjectExists(names.code_D_erreur_HeaderViewItem),
        waitForObjectExists(names.description_d_erreur_HeaderViewItem),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_13),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_31),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_32)
    ]

    expected_strings = [
        "Settings > User event log",
        "Date, Time",
        "Error Code",
        "Error description",
        "Export logs",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "User Event Logs",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))

    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2))

    verify_login_localization("French")
    test.fail("The strings 'Settings > User event log' and 'Date, Time' were not found in the Excel localization file.")
