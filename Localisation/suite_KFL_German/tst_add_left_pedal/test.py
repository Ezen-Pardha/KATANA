# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_9),
    waitForObjectExists(names.wdTitleBar_text_QLabel_10),
    waitForObjectExists(names.presetPedalScreen_lbText_QLabel),
    waitForObjectExists(names.presetPedalScreen_lbText_QLabel_2),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_14),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_15),
    waitForObjectExists(names.presetPedalScreen_text_QLabel),
    waitForObjectExists(names.presetPedalScreen_lbText_QLabel_3),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_12)
]
    
    expected_strings = [
    "Add Preset",
    "Left Pedal",
    "Left pedal",
    "Peak Power",
    "Back",
    "Home",
    "Power",
    "Standard",
    "Next"
]    
    validate_localization(
        objects,
        "left Add/Edit Presets",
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

    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9))
    verify_login_localization("German")
    test.fail("Most strings on this screen are not localized")
    test.fail("Requires Q property TO read other Strings From that Screen")
    
    
    
    
    
    
