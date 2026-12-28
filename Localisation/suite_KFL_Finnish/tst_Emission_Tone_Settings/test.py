
# -*- coding: utf-8 -*-

import names
from common import *


def normalize_text(text):
    return " ".join(str(text).split())


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.s_teilyn_niasetukset_TabItem),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel),
        waitForObject(names.wdLeftToneButtons_lbText_QLabel),
        waitForObject(names.wdLeftToneButtons_lbText_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_3),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_4),
        waitForObject(names.wdRightToneButtons_lbText_QLabel),
        waitForObject(names.wdRightToneButtons_lbText_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_5),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_6),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_7),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_8),
        waitForObject(names.frRightButtons_lbText_QLabel_7),
        waitForObject(names.frLeftButtons_lbText_QLabel_11),
        waitForObject(names.frLeftButtons_lbText_QLabel_12)
    ]

    expected_strings = [
        "Emission Tone Settings",
        "Auto Tone Frequency",
        "On",
        "OFF",
        "Tone Pitch",
        "Tone Frequency",
        "Auto Tone Frequency",
        "On",
        "OFF",
        "Tone Frequency",
        "Tone Pitch",
        "Right",
        "Left",
        "Restore to Defaults",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Emission Tone Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log(
        "Home >> Preset Screen >> Default >> My Preferences >> Emission Tone Settings"
    )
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
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Säteilyn\nääniasetukset")
    verify_login_localization("Finnish")
    test.fail("ON was not present in the Excel strings.")
    
    
