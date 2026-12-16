# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_18),
        waitForObjectExists(names.import_Export_TabItem),
        waitForObjectExists(names.importExportSettingsWidget_text_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_22),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_23)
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
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 166, 23, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Import /\nExport")
    verify_login_localization("English")
  