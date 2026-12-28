# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.systeminnstillinger_TabItem),
        waitForObjectExists(names.standardinnstillinger_for_siktestr_le_TabItem),
        waitForObjectExists(names.innstillinger_for_emisjonstoner_TabItem),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))

    verify_login_localization("Norwegian")
    
