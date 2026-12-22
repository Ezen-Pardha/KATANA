import names
from common import *


def main():
    test.log("The TC contains the SVV tag from GUI-ETS-001 to GUI-ETS-004")
    select_wired_footswitch()
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12))
    mouseClick(waitForObject(names.userSettingsWidget_WdLabel))
    mouseClick(waitForObject(names.userSettingsWidget_WdLabel))
    mouseClick(waitForObject(names.userSettingsWidget_WdLabel_2))
    clickButton(waitForObject(names.sbScreenClickButtons_Disabled_WdToolButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_13))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_6).text), "Restore to Defaults?")
    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_System_Settings_defaults_will_be_restored_Do_you_wish_to_continue_div_QLabel).text), "<div style=\"line-height:130%\">System Settings defaults will be restored. Do you wish to continue?</div>")

    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_25).text), "No")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_19).text), "Yes")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_18))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Aiming Beam\nDefaults")
    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2).text), "Continuous")
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_3))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_12))
    test.compare(str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel_3).text), "Restore to Defaults?")
    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Aiming_Beam_defaults_will_be_restored_Do_you_wish_to_continue_div_QLabel).text), "<div style=\"line-height:130%\">Aiming Beam defaults will be restored. Do you wish to continue?</div>")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_21).text), "No")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_19).text), "Yes")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_18))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Emission Tone\nSettings")
    mouseClick(waitForObject(names.wdLeftToneButtons_lbText_QLabel))
    mouseClick(waitForObject(names.wdRightToneButtons_lbText_QLabel))
    mouseClick(waitForObject(names.emissionToneSettingsWidget_text_QLabel_6))
    clickButton(waitForObject(names.emissionToneSettingsWidget_btDecrease_WdPushButton_2))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_13))
    test.compare(str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel_3).text), "Restore to Defaults?")
    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Emission_Tone_Settings_defaults_will_be_restored_Do_you_wish_to_continue_div_QLabel).text), "<div style=\"line-height:130%\">Emission Tone Settings defaults will be restored. Do you wish to continue?</div>")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_21).text), "No")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_20).text), "Yes")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_18))
    test.passes("Restore Button Functionality had been Checked")
    
    
