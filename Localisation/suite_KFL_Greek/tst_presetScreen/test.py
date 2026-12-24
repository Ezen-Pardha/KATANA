# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_5),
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
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 319, 17, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece")
    test.fail("Default string is not present in the excel")
