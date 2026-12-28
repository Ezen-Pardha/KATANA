# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.j_rjestelm_n_asetukset_TabItem),
        waitForObjectExists(names.t_ht_yss_teen_oletusarvot_TabItem),
        waitForObjectExists(names.s_teilyn_niasetukset_TabItem),
        waitForObjectExists(names.userSettingsWidget_text_QLabel),
        waitForObjectExists(names.userSettingsWidget_text_QLabel_2),
        waitForObjectExists(names.userSettingsWidget_text_QLabel_3),
        waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel),
        waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_7),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_11),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_12)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 305, 102, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 197, 43, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 196, 6, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish")
    test.fail("No localized string found for Default > My Preferences")
