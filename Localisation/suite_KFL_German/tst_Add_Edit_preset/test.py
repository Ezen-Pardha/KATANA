# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_8),
    waitForObjectExists(names.presetEditScreen_text_QLabel),
    waitForObjectExists(names.presetEditScreen_text_QLabel_2),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_9),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_10),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_11),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_12),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_13)
]
    
    expected_strings = [
    "Settings> Add/Edit Preset",
    "Select a preset to edit",
    "Default Presets",
    "Add",
    "Edit",
    "Delete",
    "Home",
    "Back"
]    
    validate_localization(
        objects,
        "Add/Edit Presets",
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

    mouseClick(waitForObject(names.homeScreen_wdBottom_QWidget))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_7))
    
    verify_login_localization("German")
    test.fail("Most strings on this screen are not localized")
    
    
    
    
    
    
