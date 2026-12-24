import names
from common import *


def main():
    test.log("The TC contains the SVV tag from GUI-ETS-001 to GUI-ETS-004")
    select_wired_footswitch()
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12))
    test.compare(waitForObjectExists(names.system_Settings_TabItem).text, "System\nSettings")
    test.compare(str(waitForObjectExists(names.userSettingsWidget_text_QLabel).text), "Brightness")
    test.compare(str(waitForObjectExists(names.userSettingsWidget_text_QLabel_2).text), "Volume")
    test.compare(str(waitForObjectExists(names.userSettingsWidget_text_QLabel_3).text), "Screen Clicks")
    test.compare(str(waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel).text), "Disabled")
    test.compare(str(waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel_2).text), "Enabled")
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Aiming Beam\nDefaults")
    test.compare(waitForObjectExists(names.aiming_Beam_Defaults_TabItem).text, "Aiming Beam\nDefaults")
    test.compare(str(waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel).text), "Intensity")

    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_4).text), "OFF")
    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2).text), "Blink")
    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3).text), "Continuous")
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Emission Tone\nSettings")
    test.compare(waitForObjectExists(names.emission_Tone_Settings_TabItem).text, "Emission Tone\nSettings")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel).text), "Left")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_3).text), "Auto Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_6).text), "Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_8).text), "Tone\nPitch")
    test.compare(str(waitForObjectExists(names.wdLeftToneButtons_On_WdToolButton).text), "On")
    test.compare(str(waitForObjectExists(names.wdLeftToneButtons_lbText_QLabel_4).text), "Off")

    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_2).text), "Right")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_5).text), "Auto Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_7).text), "Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_4).text), "Tone\nPitch")
    test.compare(str(waitForObjectExists(names.wdRightToneButtons_lbText_QLabel).text), "On")
    test.compare(str(waitForObjectExists(names.wdRightToneButtons_lbText_QLabel_2).text), "Off")

