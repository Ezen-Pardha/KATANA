# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        
        waitForObjectExists(names.wdTitleBar_text_QLabel_4),
        waitForObjectExists(names.homeScreen_lbPhysician_QLabel),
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
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece")

    
