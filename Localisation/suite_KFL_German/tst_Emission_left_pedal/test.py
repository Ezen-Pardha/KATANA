# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel),
    waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel),
    waitForObjectExists(names.treatmentScreen_lbText_QLabel),
    waitForObjectExists(names.treatmentScreen_lbText_QLabel_3),
    waitForObjectExists(names.treatmentScreen_lbText_QLabel_2)
]
    
    expected_strings = [
    "Total Energy ",
    "Total Laser Time ",
    "Back",
    "Home",
    "Aiming"
]    
    validate_localization(
        objects,
        "EmissionLeft Pedal",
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
    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
    clickButton(waitForObject(names.treatmentScreen_emuLeftButton_QToolButton))
    verify_login_localization("German")
    test.fail("Unable to read an individual string from the screen; instead, it is reading the entire screen content.")
 
