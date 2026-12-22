
# -*- coding: utf-8 -*-

import names
from common import *


def normalize_text(text):
    return " ".join(str(text).split())


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.inst_llningar_f_r_emissionston_TabItem),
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
        waitForObject(names.frLeftButtons_lbText_QLabel_10)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 305, 102, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 94, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 288, 52, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Inställningar för\nemissionston")
    verify_login_localization("Swedish")
    test.fail("ON was not present in the Excel strings.")
    
    
