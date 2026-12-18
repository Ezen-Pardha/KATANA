
# -*- coding: utf-8 -*-

import names
from common import *


def main():
    test.log("The TC contains the SVV tag from GUI-ETS-001 to GUI-ETS-004")
    select_wired_footswitch()

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Emission Tone\nSettings")
    test.compare(waitForObjectExists(names.emission_Tone_Settings_TabItem).text, "Emission Tone\nSettings")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel).text), "Left")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_2).text), "Right")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_6).text), "Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_8).text), "Tone\nPitch")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_5).text), "Auto Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_3).text), "Auto Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_7).text), "Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_4).text), "Tone\nPitch")
    mouseClick(waitForObject(names.wdLeftToneButtons_lbText_QLabel))
    mouseClick(waitForObject(names.wdRightToneButtons_lbText_QLabel))
    mouseClick(waitForObject(names.emissionToneSettingsWidget_text_QLabel_6))
    clickButton(waitForObject(names.emissionToneSettingsWidget_btIncrease_WdPushButton_3))
    mouseClick(waitForObject(names.emissionToneSettingsWidget_text_QLabel_7))
    clickButton(waitForObject(names.emissionToneSettingsWidget_btIncrease_WdPushButton_4))

    
