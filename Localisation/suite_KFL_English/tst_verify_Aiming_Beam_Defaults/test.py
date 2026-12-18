
# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.aiming_Beam_Defaults_TabItem),
        waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2),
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 305, 102, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 244, 91, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10), 200, 33, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Aiming Beam\nDefaults")
    verify_login_localization("English")
