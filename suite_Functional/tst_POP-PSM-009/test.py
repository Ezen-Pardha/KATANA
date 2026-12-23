# -*- coding: utf-8 -*-

import names


def main():
    test.log("SVV TAG: POP-PSM-009-POP-PSM-013")
    test.log("SVV TAG: POP-PSM-009 --Pulse Mode Popup Pulse Energy Increase Caution Message") 
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel), 184, 4, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    snooze(2)

    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)
    
    if actual_title == "Home":
        test.passes("Home page title verification Passed.")
    else:
        test.fail("Home page title verification Failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3), 221, 14, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)

    if actual_title == "Manual":
        test.passes("Manual page title verification Passed.")
    else:
        test.fail("Manual page title verification Failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon), 50, 61, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_4), 129, 46, Qt.NoModifier, Qt.LeftButton)
    """ Verify Fine Particle text"""
    actual_particle = str(waitForObjectExists(names.wdCentral_lbText_QLabel_5).text)
    
    if actual_particle == "Fine Particle":
        test.passes("Successfully verified Fine Particle button in the popup.")
    else:
        test.fail("Fine Particle button verification failed. Actual: " + actual_particle)
    
    """Verify Average Power warning message"""
    actual_warning = str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text)
    if actual_warning == "Average power will be increased. Check settings prior to firing the laser.":
        test.passes("Successfully verified Average Power warning message in the popup." + actual_warning)
    else:
        test.fail("Average Power warning message verification failed. Actual: " + actual_warning)
        
    test.log("SVV TAG: POP-PSM-010 --Pulse Mode Popup Pulse Energy Decrease Caution Message")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_16), 107, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4), 115, 14, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)
    
    if actual_title == "Home":
        test.passes("Home page title verification Passed.")
    else:
        test.fail("Home page title verification Failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon), 328, 92, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_gridHolder_QWidget), 560, 279, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.factoryPresetSelectionScreen_text_QLabel).text), "Lithotripsy")
    actual_title = str(waitForObjectExists(names.factoryPresetSelectionScreen_text_QLabel).text)

    if actual_title == "Lithotripsy":
        test.passes("Successfully verified Lithotripsy text.")
    else:
        test.fail("Lithotripsy text verification failed. Actual: " + actual_title)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2), 66, 97, Qt.NoModifier, Qt.LeftButton)
   
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)
    
    if actual_title == "Lithotripsy > Bladder Stone":
        test.passes("Successfully verified Lithotripsy > Bladder Stone page title.")
    else:
        test.fail("Page title verification failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_2, 55666), 124, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_4), 99, 39, Qt.NoModifier, Qt.LeftButton)
    """Verify Fine Particle text"""
    actual_particle = str(waitForObjectExists(names.wdCentral_lbText_QLabel_5).text)
    
    if actual_particle == "Fine Particle":
        test.passes("Successfully verified Fine Particle text in the popup.")
    else:
        test.fail("Fine Particle text verification failed. Actual: " + actual_particle)
    
    """Verify Average Power warning message"""
    actual_warning = str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text)
    
    if actual_warning == "Average power will be decreased. Check settings prior to firing the laser.":
        test.passes("Successfully verified Average Power decreased warning message in the popup." + actual_warning)
    else:
        test.fail("Average Power warning message verification failed. Actual: " + actual_warning)
    
    test.log("SVV TAG: POP-PSM-011 --Pulse Mode Popup Average Power Increase Caution Message") 
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_12), 144, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4, 56965), 44, 17, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)
    
    if actual_title == "Home":
        test.passes("Home page title verification Passed.")
    else:
        test.fail("Home page title verification Failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3), 339, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frBody_WdValueWheelCylinder), 9, 93, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton))
    """Verify Pulse Energy Decrease button at minimum value"""
    snooze(3)
    decrease_button = waitForObjectExists(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton)
    
    if decrease_button.visible and decrease_button.enabled:
        test.fail("Pulse Energy Decrease button is still enabled. Minimum value is not reached.")
    else:
        test.passes("Successfully verified that the Pulse Energy Decrease button is disabled/hidden at the minimum value.")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon), 142, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_5), 97, 5, Qt.NoModifier, Qt.LeftButton)
    """Verify Pulse Mode adjustment popup message"""
    actual_popup_text = str(waitForObjectExists(names.wdPopup_text_QLabel_4).text)
    
    if actual_popup_text == "Left: Select Mode":
        test.passes("Successfully verified Pulse Mode adjustment popup.")
    else:
        test.fail("Pulse Mode popup verification failed. Actual: " + actual_popup_text)
    
    """Verify Average Power increase caution message"""
    actual_warning = str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text)
    
    if actual_warning == "Average power will be increased. Check settings prior to firing the laser.":
        test.passes("Successfully verified the caution message indicating that Average Power will be increased.")
    else:
        test.fail("Average Power increase caution message verification failed. Actual: " + actual_warning)
           
    test.log("SVV TAG: POP-PSM-012 --Pulse Mode Popup Average Power Increase Caution Message")     

    """Verify Home screen"""

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_11), 136, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4), 77, 12, Qt.NoModifier, Qt.LeftButton)
    actual_home_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)
    
    if actual_home_title == "Home":
        test.passes("Successfully verified that the Home screen is displayed.")
    else:
        test.fail("Home screen verification failed. Actual title: " + actual_home_title)
    
    
    """Navigate to Manual screen"""

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 301, 94, Qt.NoModifier, Qt.LeftButton)
    actual_manual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)
    
    if actual_manual_title == "Manual":
        test.passes("Successfully verified that the program exits to the Manual screen.")
    else:
        test.fail("Manual screen verification failed. Actual title: " + actual_manual_title)
    
    
    """Increase Pulse Energy to maximum"""
    for i in range(10):
        increase_button = waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    
        if increase_button.enabled:
            clickButton(increase_button)
            snooze(3)
        else:
            break
    
    """Verify maximum Pulse Energy"""
    increase_button = waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    
    if not increase_button.enabled:
        test.passes("Successfully verified that the maximum Pulse Energy value is reached.")
    else:
        test.fail("Maximum Pulse Energy verification failed. Increase button is still enabled.")
    
    
    """Select a new Pulse Mode"""
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon), 27, 25, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_5), 63, 11, Qt.NoModifier, Qt.LeftButton)
    
    """Verify Fine Particle selection"""
    actual_particle = str(waitForObjectExists(names.wdCentral_lbText_QLabel_5).text)
    
    if actual_particle == "Fine Particle":
        test.passes("Successfully verified Fine Particle pulse mode selection.")
    else:
        test.fail("Fine Particle selection verification failed. Actual: " + actual_particle)
     
    """Verify Average Power decrease caution message"""

    if object.exists(names.wdCentral_lbHeaderRightText_QLabel):
        actual_warning = str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text)
    
        if actual_warning == "Average power will be decreased. Check settings prior to firing the laser.":
            test.passes("Successfully verified the Average Power decrease caution message.")
        else:
            test.fail("Caution message verification failed. Actual message: " + actual_warning)
    
    else:
        test.fail("Caution message verification failed. Average Power decrease warning message is not displayed in the popup.")
    
   
    
   
    
