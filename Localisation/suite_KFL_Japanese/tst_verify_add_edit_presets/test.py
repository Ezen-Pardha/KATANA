# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_6),
        waitForObjectExists(names.presetEditScreen_text_QLabel),
        waitForObjectExists(names.presetEditScreen_text_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_9),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_12),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_13)
        
    ]

    expected_strings = [
        "Settings > Add/Edit Preset",
        "Select to edit Preset",
        "Default Presets",
        "Back",
        "Home",
        "Add"
    ]

    validate_localization(
        objects,
        "Settings > Add/Edit presets",
        expected_strings,
        language,
        EXCEL_PATH
    )

def main():
    test.log("Home >>Preset Screen>>Default >> Add/Edit Presets")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_7))
    verify_login_localization("Japanese")
    test.fail("Default Presets and Presets were not found in the Excel sheet.")

    
    
    
    
    
    
    
