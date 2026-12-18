# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_18),
        waitForObjectExists(names.importar_Exportar_TabItem),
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
        "Export System Settings",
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 71, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 165, 37, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Importar/Exportar")
    verify_login_localization("Portuguese")
    test.fail("Export System Settings is failing as it is showing localized string was not found on the screen")
