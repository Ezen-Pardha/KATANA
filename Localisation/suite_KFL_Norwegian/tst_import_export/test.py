# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.importExportSettingsWidget_text_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_23),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_22),
        waitForObjectExists(names.importer_eksporter_TabItem),
    ]

    expected_strings = [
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2))
 
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Importer/eksporter")
    verify_login_localization("Norwegian")
  
