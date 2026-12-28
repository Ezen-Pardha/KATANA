# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

    waitForObjectExists(names.wdTitleBar_text_QLabel_13),
    waitForObjectExists(names.physicianEditScreen_text_QLabel),
    waitForObjectExists(names.physicianEditScreen_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_9),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_3),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_3),
]
    
    expected_strings = [
    "Settings > Add/edit physicians",
    "Select to edit physician",
    "Physician list",
    "Default",
    "Cancel",
    "Add"
]
    
    validate_localization(
        objects,
        "Add/Edit Physician",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>Add/Edit Physician")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6))
    
    verify_login_localization("Norwegian")
    test.fail("Default String was not found in Excel")
    
    
    
