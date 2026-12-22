# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel),
        waitForObjectExists(names.wdTitleBar_text_QLabel_13),
        waitForObjectExists(names.treatmentScreen_text_QLabel),
        waitForObjectExists(names.treatmentScreen_text_QLabel_2),
        waitForObjectExists(names.treatmentScreen_text_QLabel_3),
        waitForObjectExists(names.treatmentScreen_text_QLabel_4),
        waitForObjectExists(names.pulseModeWidget_text_QLabel),
        waitForObjectExists(names.pulseModeWidget_lbUnit_QLabel),
        waitForObjectExists(names.pulseModeWidget_lbText_QLabel),
        waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2),
        waitForObjectExists(names.treatmentScreen_Standby_WdPushButton),
        waitForObjectExists(names.treatmentScreen_Ready_WdPushButton),
        waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel),
        waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel),
        waitForObjectExists(names.treatmentScreen_lbText_QLabel),
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_2),
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3)
        
    ]

    expected_strings = [
        "Manual",
        "remaining",
        "Left",
        "Left Pedal",
        "Right Pedal",
        "Right",
        "Power",
        "W",
        "Standard",
        "Peak\nPower",
        "Standby",
        "Ready",
        "Total Energy",
        "Total Laser Time",
        "Back",
        "Home",
        "Aiming"
    ]

    validate_localization(
        objects,
        "Manual",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():
    test.log("Home>>Manual>>Standby")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 337, 108, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("Unable to read pulse energy and frequency because of Q_property. Power string is failing because it is present as Effekt in excel and Styrka in the application.")
