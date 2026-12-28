# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

    waitForObjectExists(names.wdTitleBar_text_QLabel_7),
    waitForObjectExists(names.factoryPresetSelectionScreen_text_QLabel),
    waitForObjectExists(names.factoryPresetSelectionScreen_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_lbText_WdOutlinedLabel),
    waitForObjectExists(names.wdScrollArea_lbText_WdOutlinedLabel_2),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel)
]
    
    expected_strings = [
    "Set Up Treatment",
    "Soft tissue",
    "Please Select treatment",
    "Ablate / Excise",
    "Incise",
    "Back"
]
    validate_localization(
        objects,
        "Soft Tissue",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Soft Tissue")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 156, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 90, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 26, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 41, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_2), 206, 14, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Norwegian") 
    
