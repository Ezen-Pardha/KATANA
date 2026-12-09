# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_11),
        waitForObjectExists(names.individualPresetScreen_text_QLabel),
        waitForObjectExists(names.individualPresetScreen_text_QLabel_2),
        waitForObjectExists(names.wdScrollArea_text_QLabel_8),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_4),
        waitForObjectExists(names.frRightButtons_lbText_QLabel)
        
        
        
    ]

    expected_strings = [
        "Set Up Treatment",
        "My presets",
        "Please select a physician",
        "Back",
        "Add/Edit Physician"
        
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 311, 95, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English")
    test.fail("Default string is not present in the excel")
