# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_7),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel),
    waitForObjectExists(names.einstellungen_f_r_Emissionst_ne_TabItem),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_2),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_3),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_4),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_5),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_6),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_7),
    waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_8),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_8),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_10),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_11)
]
    
    expected_strings = [
    "Default > My Preferences",
    "Left",
    "Emission Tone Settings",
    "Auto Tone Frequency",
    "Tone Frequency",
    "Tone Pitch",
    "Right",
    "Auto Tone Frequency",
    "Tone Frequency",
    "Tone Pitch",
    "Restore to Defaults",
    "Back",
    "Home"
]    
    validate_localization(
        objects,
        "Emission Tone",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.physicianPresetsScreen_wdToolBar_WdToolBar))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Einstellungen für\nEmissionstöne")
    verify_login_localization("German")
    test.fail("String Default>> My preference was not found in Excel")


    
