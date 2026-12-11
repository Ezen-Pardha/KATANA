# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.individualPresetScreen_text_QLabel),
    waitForObjectExists(names.wdTitleBar_text_QLabel_5),
    waitForObjectExists(names.individualPresetScreen_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_8),
    waitForObjectExists(names.frRightButtons_lbText_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_4)
]
    expected_strings = [
    "My Presets",
    "Set Up Treatment",
    "Please select a physician",
    "Default",
    "Add/Edit Physician",
    "Back"
]
    
    validate_localization(
        objects,
        "Preset Screen",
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

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    verify_login_localization("German")
    test.fail("String Default was not preset In the Excel")

    
