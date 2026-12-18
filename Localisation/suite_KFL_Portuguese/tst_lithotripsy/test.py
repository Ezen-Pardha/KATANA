# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

    waitForObjectExists(names.wdTitleBar_text_QLabel_14),
    waitForObjectExists(names.factoryPresetSelectionScreen_text_QLabel),
    waitForObjectExists(names.factoryPresetSelectionScreen_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_lbText_WdOutlinedLabel),
    waitForObjectExists(names.wdScrollArea_lbText_WdOutlinedLabel_2),
    waitForObjectExists(names.wdScrollArea_lbText_WdOutlinedLabel_3),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel)
    ]
    
    expected_strings = [
    "Set Up Treatment",
    "Lithotripsy",
    "Please Select treatment",
    "Renal stone",
    "Bladder stone",
    "Ureteral stone",
    "Back"
    ]
    validate_localization(
        objects,
        "Lithotripsy",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>lithotripsy")
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon), 168, 115, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese") 
    
