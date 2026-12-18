# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_7),
    waitForObjectExists(names.systemeinstellungen_TabItem),
    waitForObjectExists(names.userSettingsWidget_text_QLabel),
    waitForObjectExists(names.userSettingsWidget_text_QLabel_2),
    waitForObjectExists(names.userSettingsWidget_text_QLabel_3),
    waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel),
    waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel_2),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_10),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_11),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_8)
]
    
    expected_strings = [
    "Default > My Preferences",
    "System Settings",
    "Brightness",
    "Volume",
    "Screen Clicks",
    "Disabled",
    "Enabled",
    "Back",
    "Home",
    "Restore to Defaults"
]
    
    validate_localization(
        objects,
        "System Settings",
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

    mouseClick(waitForObject(names.physicianPresetsScreen_wdToolBar_WdToolBar))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    verify_login_localization("German")
    test.fail("String Default>> My preference was not found in Excel")


    
