# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_8),
        waitForObjectExists(names.presetEditScreen_text_QLabel),
        waitForObjectExists(names.presetEditScreen_text_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_12),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_13),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_9)
        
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 341, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 111, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10), 68, 26, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese")
    test.fail("Default Presets and Presets were not found in the Excel sheet.")
