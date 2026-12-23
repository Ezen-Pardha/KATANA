# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_8),
        waitForObjectExists(names.presetEditScreen_text_QLabel),
        waitForObjectExists(names.presetEditScreen_text_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_8),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_10),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_11)
        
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 341, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 97, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_9), 66, 10, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
    test.fail("Default Presets and Presets were not found in the Excel sheet.")
