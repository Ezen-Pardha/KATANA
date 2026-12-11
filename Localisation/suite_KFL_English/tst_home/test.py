# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_4),
        waitForObjectExists(names.homeScreen_lbPhysician_QLabel),
        waitForObjectExists(names.homeScreen_lbText_QLabel_4),
        waitForObjectExists(names.homeScreen_lbText_QLabel_4),
        waitForObjectExists(names.homeScreen_lbText_QLabel_3),
        waitForObjectExists(names.homeScreen_lbProcedure_QLabel),
        waitForObjectExists(names.homeScreen_lbText_QLabel),
        waitForObjectExists(names.homeScreen_lbText_QLabel_2),
        waitForObjectExists(names.homeScreen_lbText_QLabel_5),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_5),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_2)
         
        
        
    ]

    expected_strings = [
        "Home",
        "Physician Presets",
        "My presets",
        "Manual",
        "Lithotripsy",
        "Soft Tissue",
        "BPH",
        "Settings",
        "Log off",
        "Procedure Presets",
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
    verify_login_localization("English")

    
