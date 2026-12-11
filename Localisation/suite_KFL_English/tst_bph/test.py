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
    waitForObjectExists(names.frLeftButtons_lbText_QLabel)
]
    
    expected_strings = [
    "Set Up Treatment",
    "BPH",
    "please Select treatment",
    "Enucleation",
    "Vaporization",
    "Back"
]
    validate_localization(
        objects,
        "BPH",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>BPh")
    select_wired_footswitch()
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_3), 159, 115, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English") 
    
    
    
