# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

    waitForObjectExists(names.wdTitleBar_text_QLabel_15),
    waitForObjectExists(names.physicianEditScreen_text_QLabel),
    waitForObjectExists(names.physicianEditScreen_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_9),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_3),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_13),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_3),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_14)
]
    
    expected_strings = [
    "Settings > Add/edit physicians",
    "Select to edit physician",
    "Physician list",
    "Default",
    "Cancel",
    "Delete",
    "Add",
    "Edit"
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 55, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 211, 26, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("Default String was not found in Excel")
    
    
    
