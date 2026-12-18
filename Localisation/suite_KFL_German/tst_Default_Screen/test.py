# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_6),
    waitForObjectExists(names.physicianPresetsScreen_lbSelectPreset_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_8),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_9),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_6),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_7)
]
    expected_strings = [
    "Home > Default",
    "Default Presets",
    "Back",
    "Home",
    "My Preferences",
    "Add/Edit"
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

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    verify_login_localization("German")
    test.fail("String Default Presets was not preset In the Excel")

    
