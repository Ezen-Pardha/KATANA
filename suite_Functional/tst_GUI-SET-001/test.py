# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-SET-001GUI-SET-014")
    test.log("SVV TAG: GUI-SET-001 Settings Screen Provides Treatment Logs Button")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel), 98, 2, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 58, 9, Qt.NoModifier, Qt.LeftButton)
    snooze(3)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel), 94, 100, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_4).text), "Settings > Treatment Logs")
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_4).text)

    if Object == "Settings > Treatment Logs":
        test.passes("Treatment Logs page is displayed and verified.")
    else:
        test.fail("Treatment Logs page is not displayed.")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_13), 164, 15, Qt.NoModifier, Qt.LeftButton)  
    test.log("SVV TAG: GUI-SET-002 Settings Screen Provides Back Button")
    
    Object = str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_7).text)
    
    if Object == "Back":
        test.passes("Back button is available in Treatment Logs screen.")
        mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 96, 5, Qt.NoModifier, Qt.LeftButton)
    else:
        test.fail("Back button is not available in Treatment Logs screen.")
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_8).text)
    if Object == "Home":
        test.passes("Home page is displayed and verified.")
    else:
        test.fail("Home page is not displayed.")
   
    test.log("SVV TAG: GUI-SET-003 Settings Screen Provides Add/Edit Presets Button")

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 46, 7, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")
    
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_2, 47985), 109, 95, Qt.NoModifier, Qt.LeftButton)

    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_9).text)

    if Object == "Settings > Add/Edit Preset":
        test.passes("Add/Edit Preset screen is displayed and verified.")
    else:
        test.fail("Add/Edit Preset screen is not displayed.")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_14), 154, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15), 148, 8, Qt.NoModifier, Qt.LeftButton)    
    test.log("SVV TAG: GUI-SET-004 Settings Screen Provides Add / Edit Physicians Button")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 54, 10, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4), 217, 39, Qt.NoModifier, Qt.LeftButton)
    
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_10).text)

    if Object == "Settings > Add/Edit Physicians":
        test.passes("Add/Edit Physician page is displayed and verified.")
    else:
        test.fail("Add/Edit Physician page is not displayed.")
        
    test.log("SVV TAG: GUI-SET-005 Settings Screen Provides Reset Counters Button")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_5), 158, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15), 90, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 36, 10, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 109, 22, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_11).text)

    if Object == "Settings > Reset Counters":
        test.passes("Reset Counters page is displayed and verified.")
    else:
        test.fail("Reset Counters page is not displayed.")
        
    test.log("SVV TAG: GUI-SET-006 Settings Screen Provides Wireless Pedal Button")
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_16), 152, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15), 152, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 39, 13, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 95, 15, Qt.NoModifier, Qt.LeftButton)
    
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_12).text)

    if Object == "Settings > Wireless Footswitch":
        test.passes("Wireless Footswitch page is displayed and verified.")
    else:
        test.fail("Wireless Footswitch page is not displayed.")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_17), 139, 10, Qt.NoModifier, Qt.LeftButton)
        
    test.log("SVV TAG: GUI-SET-007 Settings Screen Provides Language Button")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 28, 5, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    test.passes("Clicked down arrow button in navigation")
    test.compare(str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text), "2/2")
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)

    if Object == "2/2":
        test.passes("Page navigation is verified. Current page is 2/2.")
    else:
        test.fail("Page navigation is incorrect. Expected 2/2, but found: " + Object)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 232, 10, Qt.NoModifier, Qt.LeftButton)
    
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_13).text)

    if Object == "Settings > Language":
        test.passes("Language page is displayed and verified.")
    else:
        test.fail("Language page is not displayed.")
   
    test.log("SVV TAG: GUI-SET-008 Settings Screen Provides Software Version Button") 
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_2))
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_3))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 88, 4, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)

    if Object == "2/2":
        test.passes("Page navigation is verified. Current page is 2/2.")
    else:
        test.fail("Page navigation is incorrect. Expected 2/2, but found: " + Object)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 218, 9, Qt.NoModifier, Qt.LeftButton)
    
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_14).text)

    if Object == "Settings > Software Version":
        test.passes("Software Version page is displayed and verified.")
    else:
        test.fail("Software Version page is not displayed.")
   
    test.log("SVV TAG: GUI-SET-009 Settings Screen Provides Service Button")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_18), 74, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 65, 9, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if Object == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")
    
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)

    if Object == "2/2":
        test.passes("Page navigation is verified. Current page is 2/2.")
    else:
        test.fail("Page navigation is incorrect. Expected 2/2, but found: " + Object)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 23, 91, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.header_text_QLabel).text)

    if Object == "SERVICE LOGIN":
        test.passes("Service Login Screen is displayed and verified.")
    else:
        test.fail("Service Login Screen is not displayed.")
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_19), 71, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15), 71, 10, Qt.NoModifier, Qt.LeftButton)

    test.log("SVV TAG: GUI-SET-0010 Settings Screen Provides Service Button")
    """Step 1: Select Settings button"""
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 28, 5, Qt.NoModifier, Qt.LeftButton)
    
    """Verify main Settings screen"""
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if Object == "Settings":
        test.passes("Main Settings screen is displayed.")
    else:
        test.fail("Main Settings screen is not displayed.")
    
    """Step 2: Select Down button"""
    
    clickButton(waitForObject(names.wdScrollArea_btUpArrow_WdPushButton_3))
    snooze(3)

    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    
    """Verify second page"""
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)
    
    if Object == "2/2":
        test.passes("Second page of Settings main menu is displayed.")
    else:
        test.fail("Second page of Settings main menu is not displayed.")
    
    """Step 3: Select Up button"""
    clickButton(waitForObject(names.wdScrollArea_btUpArrow_WdPushButton_3))
    
    """ Verify first page"""
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)
    
    if Object == "1/2":
        test.passes("First page of Settings main menu is displayed.")
    else:
        test.fail("First page of Settings main menu is not displayed.")
        
    test.log("SVV TAG: GUI-SET-0011 Settings Screen Provides system test Buttons")
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)
    
    if Object == "2/2":
        test.passes("Second page of Settings main menu is displayed.")
    else:
        test.fail("Second page of Settings main menu is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 319, 32, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_15).text)
    
    if Object == "Settings > System Test":
        test.passes("System Test screen is displayed.")
    else:
        test.fail("System Test screen is not displayed.")
        
    test.log("SVV TAG: GUI-SET-0012 Settings Screen Provides user event log Buttons")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_20), 70, 13, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if Object == "Settings":
        test.passes("Main Settings screen is displayed.")
    else:
        test.fail("Main Settings screen is not displayed.")
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)
    if Object == "2/2":
        test.passes("Second page of Settings main menu is displayed.")
    else:
        test.fail("Second page of Settings main menu is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 241, 25, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_16).text)
    
    if Object == "Settings > User Event Logs":
        test.passes("User Event Logs screen is displayed.")
    else:
        test.fail("User Event Logs screen is not displayed.")
    
    test.log("SVV TAG: GUI-SET-0013 Settings Screen Provides user event log Buttons")
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_4))
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if Object == "Settings":
        test.passes("Main Settings screen is displayed.")
    else:
        test.fail("Main Settings screen is not displayed.")
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_3).text)
    if Object == "2/2":
        test.passes("Second page of Settings main menu is displayed.")
    else:
        test.fail("Second page of Settings main menu is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel, 51313), 72, 88, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_17).text), "Settings > Fiber Information")
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_17).text)
    
    if Object == "Settings > Fiber Information":
        test.passes("Fiber Information screen is displayed.")
    else:
        test.fail("Fiber Information screen is not displayed.")
    test.log("SVV TAG: GUI-SET-0014 Settings Screen Provides system setup Buttons")
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_21), 135, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btUpArrow_WdPushButton_3))
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if Object == "Settings":
        test.passes("Main Settings screen is displayed.")
    else:
        test.fail("Main Settings screen is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 234, 11, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text)
    
    if Object == "Settings > System Setup":
        test.passes("System Setup screen is displayed.")
    else:
        test.fail("System Setup screen is not displayed.")


