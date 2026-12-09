# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-SST-026-GUI-SST-029")
    test.log("SVV TAG: GUI-SST-026 System Setup Screen Aiming beam defaults to have an off button")
    mouseClick(waitForObject(names.wdPopup_wdBottom_QWidget), 66, 43, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 77, 24, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if actual_title == "Settings":
        test.passes("Settings screen is displayed successfully")
    else:
        test.fail("Settings screen verification failed. Expected: Settings, Actual: " + actual_title)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 301, 42, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Aiming Beam\nDefaults")
    if object.exists(names.systemSetupScreen_wdTabWidget_WdTabWidget):
        clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget),
                 "Aiming Beam\nDefaults")
        test.passes("Program provides the Aiming Beam Defaults tab")
    else:
        test.fail("Aiming Beam Defaults tab is not available")
    if object.exists(names.wdRadioButtons_OFF_WdToolButton):
        off_button = waitForObject(names.wdRadioButtons_OFF_WdToolButton)

        if off_button.visible and off_button.enabled:
            clickButton(off_button)
            test.passes("Program provides an enabled OFF button to turn off the aiming beam")
        else:
            test.fail("Aiming Beam OFF button is not visible or enabled")
    else:
        test.fail("Aiming Beam OFF button is not available")
    test.log("SVV TAG: GUI-SST-027 System Setup Screen Aiming beam defaults to have a continuous button") 

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 114, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 112, 22, Qt.NoModifier, Qt.LeftButton)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    if object.exists(names.systemSetupScreen_wdTabWidget_WdTabWidget):
        clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget),
                 "Aiming Beam\nDefaults")
        test.passes("Program provides the Aiming Beam Defaults tab")
    else:
        test.fail("Aiming Beam Defaults tab is not available")
    snooze(2)
   
    if object.exists(names.wdRadioButtons_wdBottom_QWidget):
        continuous_button = waitForObject(names.wdRadioButtons_wdBottom_QWidget)

        if continuous_button.visible and continuous_button.enabled:
            mouseClick(continuous_button, 52, 36, Qt.NoModifier, Qt.LeftButton)
            test.passes("Program provides an enabled Continuous button to turn on the aiming beam continuously")
        else:
            test.fail("Continuous button is not visible or enabled")
    else:
        test.fail("Continuous button is not available")
    snooze(2)
    
    test.log("SVV TAG: GUI-SST-029 System Setup Screen Aiming beam defaults tab to include intensity adjustment")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 116, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 149, 35, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    
    if object.exists(names.systemSetupScreen_wdTabWidget_WdTabWidget):
        clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget),
                 "Aiming Beam\nDefaults")
        test.passes("Program provides the Aiming Beam Defaults tab")
    else:
        test.fail("Aiming Beam Defaults tab is not available")
    mouseClick(waitForObject(names.aimingBeamSettingsWidget_text_QLabel), 801, 36, Qt.NoModifier, Qt.LeftButton)
    if object.exists(names.frBody_lbValue_QLabel_5):
        value = str(waitForObjectExists(names.frBody_lbValue_QLabel_5).text)
    
        if value == "4/10":
            test.passes("Program displays the expected intensity value: 4/10")
        else:
            test.fail("Intensity value verification failed. Expected: 4/10, Actual: " + value)
    else:
        test.fail("Intensity value label is not available")
    clickButton(waitForObject(names.aimingBeamSettingsWidget_btDecrease_WdPushButton))
    if object.exists(names.frBody_lbValue_QLabel_5):
        value = str(waitForObjectExists(names.frBody_lbValue_QLabel_5).text)
    
        if value == "3/10":
            test.passes("correctly decreases the aiming beam intensity to 3/10")
        else:
            test.fail("Aiming beam intensity verification failed. Expected: 3/10, Actual: " + value)
    else:
        test.fail("Aiming beam intensity value label is not available")
    
    
