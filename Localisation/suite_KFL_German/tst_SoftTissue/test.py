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
    "Soft Tissue",
    "Please select treatment",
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
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_2))

    verify_login_localization("German")  
    
    
    
    
    
    
