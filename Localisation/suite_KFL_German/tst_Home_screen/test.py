# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_4),
    waitForObjectExists(names.homeScreen_lbPhysician_QLabel),
    waitForObjectExists(names.homeScreen_lbText_QLabel_4),
    waitForObjectExists(names.homeScreen_lbText_QLabel_3),
    waitForObjectExists(names.homeScreen_lbText_QLabel),
    waitForObjectExists(names.homeScreen_lbText_QLabel_2),
    waitForObjectExists(names.homeScreen_lbText_QLabel_5),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_5),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_2),
    waitForObjectExists(names.homeScreen_lbProcedure_QLabel)
]

    expected_strings = [
    "Home",
    "Physician Presets",
    "My Presets",
    "Manual",
    "Lithotripsy",
    "Soft Tissue",
    "BPH",
    "Log off",
    "Settings",
    "Procedure Presets"
]
    
    validate_localization(
        objects,
        "Home Screen",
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

    verify_login_localization("German")

    
