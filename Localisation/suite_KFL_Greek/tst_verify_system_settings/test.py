# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):
 
    objects = [
        waitForObjectExists(names.o_TabItem),
        waitForObjectExists(names.o_TabItem_2),
        waitForObjectExists(names.o_TabItem_3),
        waitForObjectExists(names.userSettingsWidget_text_QLabel),
        waitForObjectExists(names.userSettingsWidget_text_QLabel_2),
        waitForObjectExists(names.userSettingsWidget_text_QLabel_3),
        waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel),
        waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_8),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_10),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_11)
    ]

    expected_strings = [
        "System Settings",
        "Aiming Beam Defaults",
        "Emission Tone Settings",
        "Brightness",
        "Volume",
        "Screen Clicks",
        "Disabled",
        "Enabled",
        "Restore to Defaults",
        "Home",
        "Back"
    ]

    validate_localization(
        objects,
        "System Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Preset Screen >> Default >> My Preferences >> System Settings")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 367, 113, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 135, 28, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 315, 42, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece")
    test.fail("No localized string found for Default > My Preferences")
