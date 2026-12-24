# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_12),
        waitForObjectExists(names.presetEditScreen_text_QLabel),
        waitForObjectExists(names.presetEditScreen_text_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_18),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_19)
        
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 156, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 90, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 26, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 41, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 341, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_9), 187, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_11), 128, 11, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Norwegian")
    test.fail("Default Presets and Presets were not found in the Excel sheet.")
