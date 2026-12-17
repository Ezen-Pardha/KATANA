# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_17),
        waitForObjectExists(names.import_Export_TabItem),
        waitForObjectExists(names.importExportSettingsWidget_text_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21)
    ]

    expected_strings = [
        "Settings > System Setup",
        "Import / Export",
        "please Insert a USB memory stick and press the button.",
        "Import System Settings",
        "Export system settings",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Import/Export",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Settings >> System Setup >> Import/Export")

    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 71, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 137, 23, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Import/Export")
    verify_login_localization("German")
  
