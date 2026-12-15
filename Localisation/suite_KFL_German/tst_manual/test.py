# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_13),
    waitForObjectExists(names.wdTitleBar_text_QLabel),
    waitForObjectExists(names.treatmentScreen_text_QLabel),
    waitForObjectExists(names.treatmentScreen_text_QLabel_2),
    waitForObjectExists(names.pulseModeWidget_text_QLabel),
    waitForObjectExists(names.pulseModeWidget_lbText_QLabel),
    waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2),
    waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel),
    waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel),
    waitForObjectExists(names.treatmentScreen_text_QLabel_3),
    waitForObjectExists(names.treatmentScreen_text_QLabel_4),
    waitForObjectExists(names.pulseModeWidget_text_QLabel_2),
    waitForObjectExists(names.pulseModeWidget_lbText_QLabel_3),
    waitForObjectExists(names.pulseModeWidget_lbText_QLabel_4),
    waitForObjectExists(names.treatmentScreen_Standby_WdPushButton),
    waitForObjectExists(names.treatmentScreen_Ready_WdPushButton),
    waitForObjectExists(names.treatmentScreen_lbText_QLabel_2),
    waitForObjectExists(names.treatmentScreen_lbText_QLabel_3),
    waitForObjectExists(names.treatmentScreen_lbText_QLabel)
]
    
    expected_strings = [
    "remaining",
    "Manual",
    "Left",
    "Left Pedal",
    "Power",
    "Default",
    "Peak Power",
    "Total Energy ",
    "Total Laser Time ",
    "Right pedal",
    "Right",
    "Power",
    "Default",
    "Peak Power",
    "Standby",
    "Ready",
    "Aiming",
    "Home",
    "Back"
]    
    validate_localization(
        objects,
        "manual",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3))

    verify_login_localization("German")
    test.fail("All strings are not Compare because of Changes in Q-properties")
  
    
    
    
    
    
    
