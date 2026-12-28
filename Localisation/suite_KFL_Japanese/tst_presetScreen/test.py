# -*- coding: utf-8 -*-

import names
from common import *
  
def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.individualPresetScreen_text_QLabel),
        waitForObjectExists(names.individualPresetScreen_text_QLabel_2),
        waitForObjectExists(names.wdScrollArea_text_QLabel_8),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_4),
        waitForObjectExists(names.frRightButtons_lbText_QLabel)
        
    ]

    expected_strings = [
        "My presets",
        "Please select a physician",
        "Back",
        "Add/Edit Physician",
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))

    verify_login_localization("Japanese")  
