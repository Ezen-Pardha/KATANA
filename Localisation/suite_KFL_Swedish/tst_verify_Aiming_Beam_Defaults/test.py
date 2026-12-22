
# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.standardv_rden_riktstr_le_TabItem),
        waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_7),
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 305, 102, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 94, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 288, 52, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Standardvärden\nriktstråle")
    verify_login_localization("Swedish")
