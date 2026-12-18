# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
  
        waitForObjectExists(names.importa_esporta_TabItem),
        waitForObjectExists(names.importExportSettingsWidget_text_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel),
        waitForObjectExists(names.importExportSettingsWidget_lbText_QLabel_2)
    ]

    expected_strings = [
        "Import / Export",
        "please Insert a USB memory stick and press the button.",
        "Import System Settings",
        "Export system settings"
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

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2))

    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Importa/esporta")


    verify_login_localization("Italian")
    test.fail("Import and Export system settings are not localized as expected.")






