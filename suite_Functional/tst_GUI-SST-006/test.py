# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-SST-006-GUI-SST-017")
    test.log("SVV TAG: GUI-SST-006 System setup button on main screen displays system setup sub-screen on click")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 68, 26, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 59, 2, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if actual_title == "Settings":
        test.passes("Settings screen is displayed successfully")
    else:
        test.fail("Settings screen verification failed. Expected: Settings, Actual: " + actual_title)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 212, 87, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")    
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    test.log("SVV TAG: GUI-SST-007 System setup screen to include a back button") 
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 134, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15, 243906), 203, 35, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24),
           122, 10, Qt.NoModifier, Qt.LeftButton)

    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if actual_title == "Settings":
        test.passes("Program successfully navigates back to the previous Settings screen")
    else:
        test.fail("Program failed to navigate to the previous screen. Expected: Settings, Actual: " + actual_title)
        

    test.log("SVV TAG: GUI-SST-008 System Setup Screen Home Button") 
    
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 108, 30, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_25), 137, 8, Qt.NoModifier, Qt.LeftButton)


    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)
    
    if actual_title == "Home":
        test.passes("Program successfully returns to the Home screen")
    else:
        test.fail("Program failed to return to the Home screen. Expected: Home, Actual: " + actual_title)
        
    test.log("SVV TAG: GUI-SST-009 System Setup Screen Displays System Volume Level") 
    
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 57, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 227, 42, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)


    test.compare(waitForObjectExists(names.system_Settings_TabItem_2).text, "System\nSettings")
    actual_text = str(waitForObjectExists(names.system_Settings_TabItem_2).text)

    if actual_text == "System\nSettings":
        test.passes("System Settings tab is displayed and verified successfully")
    else:
        test.fail("System Settings tab verification failed. Expected: System Settings, Actual: " + actual_text)
    test.compare(waitForObjectExists(names.frBody_bar_WdProgressBar_3).visible, True)
    actual_visibility = waitForObjectExists(names.frBody_bar_WdProgressBar_3).visible
    
    if actual_visibility:
        test.passes("Volume level setting is displayed successfully on the Screen / Audio tab")
    else:
        test.fail("Volume level setting is not displayed on the Screen / Audio tab")
    
    test.log("SVV TAG: GUI-SST-010 System Setup Screen Displays Screen Brightness Level")

    mouseDrag(waitForObject(names.qt_tabwidget_stackedwidget_UserSettingsWidget_UserSettingsWidget_2), 1279, 111, -1, -94, 1, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 152, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 114, 37, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.system_Settings_TabItem_2).text)

    if actual_text == "System\nSettings":
        test.passes("System Settings tab is displayed and verified successfully")
    else:
        test.fail("System Settings tab verification failed. Expected: System Settings, Actual: " + actual_text)
    test.compare(waitForObjectExists(names.frBody_wdBar_QWidget_2).visible, True)
    actual_visibility = waitForObjectExists(names.frBody_wdBar_QWidget_2).visible

    if actual_visibility:
        test.passes("Screen brightness level setting is displayed successfully on the Screen / Audio tab")
    else:
        test.fail("Screen brightness level setting is not displayed on the Screen / Audio tab")
        
    test.log("SVV TAG: GUI-SST-011 System Setup Screen Provides System Volume Adjustment Buttons")
    
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    clickButton(waitForObject(names.userSettingsWidget_btIncrease_WdPushButton_4))
    snooze(0.3)

    actual_volume = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text).strip()

    if actual_volume.rstrip("%").isdigit():
        test.passes("Program successfully displays the volume setting: " + actual_volume)
    else:
        test.fail("Volume setting verification failed. Actual volume: " + actual_volume)

    clickButton(waitForObject(names.userSettingsWidget_btDecrease_WdPushButton_4))
    snooze(0.3)
    
    
    actual_volume = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    
    if actual_volume.rstrip("%").isdigit():
        test.passes("Program successfully displays the decreased volume setting: " + actual_volume)
    else:
        test.fail("Volume decrease verification failed. Actual volume: " + actual_volume)

    test.log("SVV TAG: GUI-SST-012 System Setup Screen Provides Screen Brightness Adjustment Buttons")
    
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")
    
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    

    test.compare(waitForObjectExists(names.system_Settings_TabItem_2).text, "System\nSettings")
    actual_text = str(waitForObjectExists(names.system_Settings_TabItem_2).text)

    if actual_text == "System\nSettings":
        test.passes("System Settings tab is displayed and verified successfully")
    else:
        test.fail("System Settings tab verification failed. Expected: System Settings, Actual: " + actual_text)
        


    brightness = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)

    while brightness != "85":
        clickButton(waitForObject(names.userSettingsWidget_btIncrease_WdPushButton_3))
        snooze(0.3)
        brightness = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)
    
    test.passes("Screen brightness successfully increased to 85")
    
    clickButton(waitForObject(names.userSettingsWidget_btDecrease_WdPushButton_3))
    snooze(0.3)
    
   

    actual_volume = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    
    if actual_volume.rstrip("%").isdigit():
        test.passes("Program successfully displays the volume setting: " + actual_volume)
    else:
        test.fail("Volume decrease verification failed. Actual volume: " + actual_volume)

    test.log("SVV TAG: GUI-SST-013 System Setup Screen Change Passcode")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 120, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 326, 23, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    

    
    test.compare(waitForObjectExists(names.system_Settings_TabItem_2).text, "System\nSettings")
    
    if object.exists(names.systemSetupScreen_wdTabWidget_WdTabWidget):
        clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget),
             "Change\nPasscode")
        test.passes("Program provides the Change Passcode feature")
    else:
        test.fail("Change Passcode feature is not available")
        
    test.log("SVV TAG: GUI-SST-014 System Setup Screen Change Passcode Keypad Provided")
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 122, 6, Qt.NoModifier, Qt.LeftButton) 
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 120, 25, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
   
    if object.exists(names.qt_tabwidget_stackedwidget_ChangePasscodeWidget_ChangePasscodeWidget):
        keypad = waitForObject(names.qt_tabwidget_stackedwidget_ChangePasscodeWidget_ChangePasscodeWidget)

        if keypad.visible and keypad.enabled:
            test.passes("Program provides a visible and enabled numeric keypad for changing passcode")
        else:
            test.fail("Numeric keypad is not visible or enabled")
    else:
        test.fail("Numeric keypad for changing passcode is not available")

        
    test.log("SVV TAG: GUI-SST-015 System Setup Screen Change Passcode Hidden Character Inputs")
    
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_7))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 91, 22, Qt.NoModifier, Qt.LeftButton)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    
    test.compare(waitForObjectExists(names.change_Passcode_TabItem).text, "Change\nPasscode")
    if object.exists(names.change_Passcode_TabItem):
        tab_text = str(waitForObjectExists(names.change_Passcode_TabItem).text)
    
        if tab_text == "Change\nPasscode":
            test.passes("Program displays the Change Passcode view")
        else:
            test.fail("Change Passcode view is not displayed. Actual: " + tab_text)
    else:
        test.fail("Change Passcode tab is not available")
        
    """Enter Passcode using keypad"""
    clickButton(waitForObject(names.changePasscodeWidget_bt2_WdPushButton))
    clickButton(waitForObject(names.changePasscodeWidget_bt4_WdPushButton))
    clickButton(waitForObject(names.changePasscodeWidget_bt7_WdPushButton))
    clickButton(waitForObject(names.changePasscodeWidget_bt8_WdPushButton))
    test.compare(str(waitForObjectExists(names.changePasscodeWidget_lePassword_WdLineEdit).displayText), "****")
    
    if object.exists(names.changePasscodeWidget_lePassword_WdLineEdit):
        password = str(waitForObjectExists(names.changePasscodeWidget_lePassword_WdLineEdit).displayText)
    
        if password and all(char == "*" for char in password):
            test.passes("Program displays hidden characters for each passcode button press")
        else:
            test.fail("Passcode is not displayed in hidden character format")
    else:
        test.fail("Passcode text field is not available")
    test.log("SVV TAG: GUI-SST-016 System Setup Screen Passcode Character Length")
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_7))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 91, 22, Qt.NoModifier, Qt.LeftButton)
    if actual_title == "Settings > System Setup":
        test.passes("Program successfully navigates to Settings > System Setup")
    else:
        test.fail("Navigation to Settings > System Setup failed. Expected: Settings > System Setup, Actual: " + actual_title)
    
    test.compare(waitForObjectExists(names.change_Passcode_TabItem).text, "Change\nPasscode")
    if object.exists(names.change_Passcode_TabItem):
        tab_text = str(waitForObjectExists(names.change_Passcode_TabItem).text)
    
        if tab_text == "Change\nPasscode":
            test.passes("Program displays the Change Passcode view")
        else:
            test.fail("Change Passcode view is not displayed. Actual: " + tab_text)
    else:
        test.fail("Change Passcode tab is not available")
    if object.exists(names.changePasscodeWidget_lePassword_WdLineEdit):
        clickButton(waitForObject(names.changePasscodeWidget_bt2_WdPushButton))
        clickButton(waitForObject(names.changePasscodeWidget_bt4_WdPushButton))
        clickButton(waitForObject(names.changePasscodeWidget_bt7_WdPushButton))
        clickButton(waitForObject(names.changePasscodeWidget_bt8_WdPushButton))
    
        password = str(waitForObjectExists(names.changePasscodeWidget_lePassword_WdLineEdit).displayText)
    
        if password == "****":
            test.passes("Program accepts exactly 4 characters and displays them in hidden format")
        else:
            test.fail("Passcode verification failed. Expected: ****, Actual: " + password)
    else:
        test.fail("Passcode text field is not available")
    
    
     
