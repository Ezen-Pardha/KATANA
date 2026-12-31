# -*- coding: utf-8 -*-

import names


def main():
    test.log("SVV TAG: POP-PSM-006-POP-PSM-008")
    test.log("SVV TAG: POP-PSM-006 --Pulse Mode Popup Banner Title")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon, 30951), 201, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)
    
    if actual_title == "Home":
        test.passes("Home page title verification Passed.")
    else:
        test.fail("Home page title verification Failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 406, 100, Qt.NoModifier, Qt.LeftButton)
    
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel).text), "Manual")
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)

    if actual_title == "Manual":
        test.passes("Manual page title verification Passed.")
    else:
        test.fail("Manual page title verification Failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon), 137, 49, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3), 104, 62, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10), 95, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2, 343099), 114, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3), 104, 63, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10), 30, 4, Qt.NoModifier, Qt.LeftButton)
    actual_left = str(waitForObjectExists(names.treatmentScreen_text_QLabel_6).text)
    
    if actual_left == "Left":
        test.passes("Left side label verification Passed.")
    else:
        test.fail("Left side label verification Failed. Actual: " + actual_left)
    
    actual_left_pedal = str(waitForObjectExists(names.treatmentScreen_text_QLabel).text)
    if actual_left_pedal == "Left Pedal":
        test.passes("Left Pedal label verification Passed.")
    else:
        test.fail("Left Pedal label verification Failed. Actual: " + actual_left_pedal)
    
    actual_right = str(waitForObjectExists(names.treatmentScreen_text_QLabel_5).text)
    if actual_right == "Right":
        test.passes("Right side label verification Passed.")
    else:
        test.fail("Right side label verification Failed. Actual: " + actual_right)
    
    actual_right_pedal = str(waitForObjectExists(names.treatmentScreen_text_QLabel_2).text)
    if actual_right_pedal == "Right Pedal":
        test.passes("Right Pedal label verification Passed.")
    else:
        test.fail("Right Pedal label verification Failed. Actual: " + actual_right_pedal)
        
    test.log("SVV TAG: POP-PSM-007 --Pulse Mode Popup OK Button")

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4), 89, 10, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")

    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)

    setWindowState(waitForObject(names.o_ScreenSwitcher), WindowState.Minimize)
    
    if actual_title == "Home":
        test.passes("Home page title verification Passed.")
    else:
        test.fail("Home page title verification Failed. Actual title: " + actual_title)     
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 420, 54, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)

    if actual_title == "Manual":
        test.passes("Manual page title verification Passed.")
    else:
        test.fail("Manual page title verification Failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.pulseModeWidget_wdBottom_QWidget), 121, 65, Qt.NoModifier, Qt.LeftButton)
    """Verify popup message"""
    actual_popup_text = str(waitForObjectExists(names.wdPopup_text_QLabel_4).text)
    
    if actual_popup_text == "Left: Select Mode":
        test.passes("Successfully verified Left: Select Mode popup message.")
    else:
        test.fail("Popup message verification failed. Actual: " + actual_popup_text)
    
    """Verify OK button"""
    actual_button_text = str(waitForObjectExists(names.wdPopup_lbText_QLabel_15).text)
    
    if actual_button_text == "OK":
        test.passes("Successfully verified OK button is displayed in the popup.")
    else:
        test.fail("OK button verification failed. Actual: " + actual_button_text)

    mouseClick(waitForObject(names.wdCentral_lbText_QLabel), 139, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10), 63, 36, Qt.NoModifier, Qt.LeftButton)
    """Verify the new pulse mode"""
    actual_pulse_mode = str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text)
    
    if actual_pulse_mode == "MRP":
        test.passes("Successfully verified that the new pulse mode is set to MRP.")
    else:
        test.fail("Pulse mode verification failed. Actual pulse mode: " + actual_pulse_mode)

    test.log("SVV TAG: POP-PSM-008 --Pulse Mode Popup Cancel Button")   
    setWindowState(waitForObject(names.o_ScreenSwitcher), WindowState.Normal)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4, 54081), 122, 7, Qt.NoModifier, Qt.LeftButton)

    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)
    if actual_title == "Home":
        test.passes("Home page title verification Passed.")
    else:
        test.fail("Home page title verification Failed. Actual title: " + actual_title) 
    snooze(3)    
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 255, 81, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)

    if actual_title == "Manual":
        test.passes("Manual page title verification Passed.")
    else:
        test.fail("Manual page title verification Failed. Actual title: " + actual_title)
        
    """Capture previously selected pulse mode"""
    previous_pulse_mode = str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text)
    
    test.passes("Successfully captured the previously selected pulse mode: " + previous_pulse_mode)
    
    """Select Pulse Mode button"""
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_2), 112, 3, Qt.NoModifier, Qt.LeftButton)
    
    """Verify popup message"""
    actual_popup_text = str(waitForObjectExists(names.wdPopup_text_QLabel_4).text)
    
    if actual_popup_text == "Left: Select Mode":
        test.passes("Successfully verified Left: Select Mode popup message.")
    else:
        test.fail("Popup message verification failed. Actual: " + actual_popup_text)
    
    """Verify Cancel button"""
    actual_button_text = str(waitForObjectExists(names.wdPopup_lbText_QLabel_16).text)
    
    if actual_button_text == "Cancel":
        test.passes("Successfully verified Cancel button is displayed in the popup.")
    else:
        test.fail("Cancel button verification failed. Actual: " + actual_button_text)
    
    """Click Cancel button"""
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_16), 145, 8, Qt.NoModifier, Qt.LeftButton)
    
    test.passes("Successfully clicked the Cancel button.")
    
    """Verify popup is closed"""
    if not object.exists(names.wdPopup_text_QLabel_4):
        test.passes("Successfully verified that the popup is closed.")
    else:
        test.fail("Popup closure verification failed. Popup is still displayed.")
    
    """Verify pulse mode is reverted to previous setting"""
    actual_pulse_mode = str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text)
    
    if actual_pulse_mode == previous_pulse_mode:
        test.passes("Successfully verified that the pulse mode is reverted to the previously selected mode: " + previous_pulse_mode)
    else:
        test.fail("Pulse mode reversion verification failed. Expected: " + previous_pulse_mode + ", Actual: " + actual_pulse_mode)    
    # test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text), "Standard")
    # mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_2), 112, 3, Qt.NoModifier, Qt.LeftButton)
    # if actual_popup_text == "Left: Select Mode":
    #     test.passes("Successfully verified Left: Select Mode popup message.")
    # else:
    #     test.fail("Popup message verification failed. Actual: " + actual_popup_text)
    #
    # """Verify OK button"""
    # actual_button_text = str(waitForObjectExists(names.wdPopup_lbText_QLabel_15).text)
    #
    # if actual_button_text == "OK":
    #     test.passes("Successfully verified OK button is displayed in the popup.")
    # else:
    #     test.fail("OK button verification failed. Actual: " + actual_button_text)
    # mouseClick(waitForObject(names.wdCentral_lbText_QLabel), 140, 4, Qt.NoModifier, Qt.LeftButton)
    # mouseClick(waitForObject(names.wdPopup_lbText_QLabel_16), 145, 8, Qt.NoModifier, Qt.LeftButton)
    # test.passes("Successfully clicked the Cancel button.")
    # test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text), "Standard")
    
    # test.breakpoint()
     
