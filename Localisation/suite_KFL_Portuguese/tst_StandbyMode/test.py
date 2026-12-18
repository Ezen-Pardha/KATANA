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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3), 211, 18, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese")
    test.fail("Unable to read pulse energy and frequency because of Q_property")
