
# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.userPreferensesScreen_wdTabWidget_WdTabWidget),
        waitForObjectExists(names.impostazioni_predefinite_del_raggio_di_puntamento_TabItem),
        waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_8),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_11),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_10)
    ]

    expected_strings = [
        "Aiming Beam Defaults",
        "Intensity",
        "OFF",
        "Blink",
        "Continuous",
        "Restore to Defaults",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Aiming Beam Defaults",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Preset Screen >> Default >> My Preferences >> Aiming Beam Defaults")

    select_wired_footswitch()
    settings_to_languages()

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))

    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Impostazioni predefinite\ndel raggio\ndi puntamento")

    verify_login_localization("Italian")
