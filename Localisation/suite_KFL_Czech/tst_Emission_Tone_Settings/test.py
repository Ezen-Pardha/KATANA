
# -*- coding: utf-8 -*-

import names
from common import *


def normalize_text(text):
    return " ".join(str(text).split())


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.nastaven_vyd_van_ho_t_nu_TabItem),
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
        waitForObject(names.frLeftButtons_lbText_QLabel_8),
        waitForObject(names.frLeftButtons_lbText_QLabel_9)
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 305, 102, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_6), 138, 85, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 151, 47, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Nastavení vydávaného\ntónu")
    verify_login_localization("Czech")
    test.fail("ON was not present in the Excel strings.")
    
    
