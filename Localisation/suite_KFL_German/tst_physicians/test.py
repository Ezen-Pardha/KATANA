# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_15),
    waitForObjectExists(names.physicianEditScreen_text_QLabel),
    waitForObjectExists(names.physicianEditScreen_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_9),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_14),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_3),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_15),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_3)
]
    
    expected_strings = [
    "settings > Add/Edit Physicians",
    "Select to edit physician",
    "Physician List",
    "Default",
    "Edit",
    "Add",
    "Delete",
    "Cancel"
]
    
    validate_localization(
        objects,
        "Add Physicians",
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
    
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6))
    verify_login_localization("German")
    test.fail("Default strings is not found in Excel")
    
    
    
    
    
    
