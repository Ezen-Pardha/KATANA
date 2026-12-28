# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel),
        waitForObjectExists(names.wdTitleBar_text_QLabel_13),
        waitForObjectExists(names.treatmentScreen_Standby_WdPushButton),
        waitForObjectExists(names.treatmentScreen_Ready_WdPushButton),
        waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel),
        waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel),
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3)
        
    ]

    expected_strings = [
        "Manual",
        "remaining",
        "Standby",
        "Ready",
        "Total Energy",
        "Total Laser Time",
        "Aiming"

    ]

    validate_localization(
        objects,
        "Manual Ready",
        expected_strings,
        language,
        EXCEL_PATH
    )

def main():
    test.log("Home>>Manual>>Ready")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 346, 55, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
    verify_login_localization("Czech")
    test.fail("Unable to read an individual string from the screen; instead, it is reading the entire screen content.")
