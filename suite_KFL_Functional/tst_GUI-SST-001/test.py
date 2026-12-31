# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-SST-001-GUI-SST-005")
    test.log("SVV TAG: GUI-SST-001 System Setup System Settings Tab")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel), 34, 3, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 49, 3, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
    settings_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if settings_title == "Settings":
        test.passes("Settings screen is displayed and verified successfully")
    else:
        test.fail("Settings screen verification failed. Expected: Settings, Actual: " + settings_title)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 280, 2, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)

    if actual_title == "Settings > System Setup":
        test.passes("Settings > System Setup screen is displayed and verified successfully")
    else:
        test.fail("Screen verification failed. Expected: Settings > System Setup, Actual: " + actual_title)
        
    test.compare(waitForObjectExists(names.system_Settings_TabItem_2).text, "System\nSettings")

    actual_text = str(waitForObjectExists(names.system_Settings_TabItem_2).text)

    if actual_text == "System\nSettings":
        test.passes("Program successfully updates the view to System Settings")
    else:
        test.fail("Program failed to update the view to System Settings. Actual view: " + actual_text)
    
    test.log("SVV TAG: GUI-SST-002 System Setup Aiming Beam Defaults Tab")

    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_7))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 83, 94, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)

    if actual_title == "Settings > System Setup":
        test.passes("Settings > System Setup screen is displayed and verified successfully")
    else:
        test.fail("Screen verification failed. Expected: Settings > System Setup, Actual: " + actual_title)
        
    
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Aiming Beam\nDefaults")

    test.compare(str(waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel_2).text), "Intensity")

    test.compare(waitForObjectExists(names.aiming_Beam_Defaults_TabItem_2).text, "Aiming Beam\nDefaults")

    actual_text = str(waitForObjectExists(names.aiming_Beam_Defaults_TabItem_2).text)

    if actual_text == "Aiming Beam\nDefaults":
        test.passes("Program successfully updates the view to Aiming Beam Defaults")
    else:
        test.fail("Program failed to update the view to Aiming Beam Defaults. Actual view: " + actual_text)
    test.log("SVV TAG: GUI-SST-003 System Setup Emission Tone Settings Tab")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 101, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.settingsScreen_wdTitleBar_WdTitleBar), 787, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 214, 24, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Emission Tone\nSettings")

    test.compare(waitForObjectExists(names.emission_Tone_Settings_TabItem_2).text, "Emission Tone\nSettings")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_9).text), "Left")
    test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_10).text), "Right")

    actual_text = str(waitForObjectExists(names.emission_Tone_Settings_TabItem_2).text)
    
    if actual_text == "Emission Tone\nSettings":
        test.passes("Program successfully updates the view to Emission Tone Settings")
    else:
        test.fail("Program failed to update the view to Emission Tone Settings. Actual view: " + actual_text)
        
    test.log("SVV TAG: GUI-SST-004 System Setup Change Passcode Tab")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 14, 85, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Change\nPasscode")
    test.compare(waitForObjectExists(names.change_Passcode_TabItem).text, "Change\nPasscode")
    test.compare(str(waitForObjectExists(names.changePasscodeWidget_lbStepFirst_WdLabel).text), "1. Please enter new Passcode")
    actual_text = str(waitForObjectExists(names.change_Passcode_TabItem).text)

    if actual_text == "Change\nPasscode":
        test.passes("Program successfully updates the view to Change Passcode")
    else:
        test.fail("Program failed to update the view to Change Passcode. Actual view: " + actual_text)
        
    test.log("SVV TAG: GUI-SST-005 System Setup Import / Export Tab")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 140, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 151, 38, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Import /\nExport")
    test.compare(waitForObjectExists(names.import_Export_TabItem).text, "Import /\nExport")
    test.compare(str(waitForObjectExists(names.importExportSettingsWidget_text_QLabel).text), "Please insert a USB memory stick and press the button.")
    actual_text = str(waitForObjectExists(names.import_Export_TabItem).text)
    if actual_text == "Import /\nExport":
        test.passes("Program successfully updates the view to Import/Export")
    else:
        test.fail("Program failed to update the view to Import/Export. Actual view: " + actual_text)
    
