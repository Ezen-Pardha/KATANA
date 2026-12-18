import names
from common import *


def main():
    test.log("The TC contains the SVV tag from GUI-ETS-001 to GUI-ETS-004")
    select_wired_footswitch()
    
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_11))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Emission Tone\nSettings")
    mouseClick(waitForObject(names.emissionToneSettingsWidget_text_QLabel_6))
    clickButton(waitForObject(names.emissionToneSettingsWidget_btIncrease_WdPushButton_2))
    mouseClick(waitForObject(names.emissionToneSettingsWidget_text_QLabel_4))
    clickButton(waitForObject(names.emissionToneSettingsWidget_btIncrease_WdPushButton_3))
    mouseClick(waitForObject(names.wdLeftToneButtons_lbText_QLabel))
    mouseClick(waitForObject(names.wdRightToneButtons_lbText_QLabel))
    mouseClick(waitForObject(names.emissionToneSettingsWidget_text_QLabel_6))
    mouseClick(waitForObject(names.emissionToneSettingsWidget_text_QLabel_8))
    clickButton(waitForObject(names.emissionToneSettingsWidget_btDecrease_WdPushButton_2))
    clickButton(waitForObject(names.emissionToneSettingsWidget_btDecrease_WdPushButton_4))
    clickButton(waitForObject(names.wdLeftToneButtons_Off_WdToolButton))
    clickButton(waitForObject(names.wdRightToneButtons_Off_WdToolButton))

    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel).text), "Left")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_2).text), "Right")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_3).text), "Auto Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_6).text), "Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_8).text), "Tone\nPitch")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_5).text), "Auto Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_7).text), "Tone\nFrequency")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_4).text), "Tone\nPitch")

