# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_11),
    waitForObjectExists(names.wdTitleBar_text_QLabel_12),
    waitForObjectExists(names.summaryPresetScreen_pbPresetName_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbText_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPhysician_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPhysicianName_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPedalSide_QLabel),
    waitForObjectExists(names.summaryPresetScreen_text_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPulseMode_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbFreq_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPower_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPeakPower_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPulseMode_QLabel_2),
    waitForObjectExists(names.summaryPresetScreen_lbFreq_QLabel_2),
    waitForObjectExists(names.summaryPresetScreen_lbPulseEnergy_QLabel),
    waitForObjectExists(names.summaryPresetScreen_lbPower_QLabel_2),
    waitForObjectExists(names.summaryPresetScreen_lbPeakPower_QLabel_2),
    waitForObjectExists(names.summaryPresetScreen_lbPedalSide_QLabel_2),
    waitForObjectExists(names.summaryPresetScreen_text_QLabel_2),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_13),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_16),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_17)
]
    
    expected_strings = [
    "3/3 - Name",
    "Settings > ... > Add Preset",
    "Preset Name",
    "Enter Preset Name",
    "Physician",
    "Default",
    "Left",
    "Left pedal",
    "Standard",
    "Frequency",
    "Power",
    "Peak Power",
    "Default",
    "Frequency",
    "Pulse Energy",
    "Power",
    "Peak Power",
    "Right",
    "Right pedal",
    "Save",
    "Back",
    "Home"
]    
    validate_localization(
        objects,
        "Add Presets",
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

    mouseClick(waitForObject(names.homeScreen_wdBottom_QWidget))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_12))

    verify_login_localization("German")
    test.fail("Default, System > Add Preset, and Enter Preset Name were not found in Excel.")
   
    
    
    
    
    
    
