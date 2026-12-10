# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-UEV-001-GUI-UEV-006")
    test.log("SVV TAG:GUI-UEV-001 User Event Logs Screen View")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 126, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3, 52002), 17, 0, Qt.NoModifier, Qt.LeftButton)
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("Settings screen is displayed successfully.")
    else:
        test.fail("Settings screen is not displayed.")
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 244, 17, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_16).text)

    if actual_title == "Settings > User Event Logs":
        test.passes("User Event Logs page title is displayed correctly.")
    else:
        test.fail("Incorrect page title. Expected: 'Settings > User Event Logs', Actual: '{}'".format(actual_title))
    
    test.log("SVV TAG:GUI-UEV-002 User Event Logs Screen Information")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_28), 58, 11, Qt.NoModifier, Qt.LeftButton)
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("Settings screen is displayed successfully.")
    else:
        test.fail("Settings screen is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 258, 36, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_16).text)

    if actual_title == "Settings > User Event Logs":
        test.passes("User Event Logs page title is displayed correctly.")
    else:
        test.fail("Incorrect page title. Expected: 'Settings > User Event Logs', Actual: '{}'".format(actual_title))
    test.log("Date/Time : " + str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text))
    test.log("Error Code : " + str(waitForObjectExists(names.tvLog_0_1_QModelIndex).text))
    test.log("Error Description : " + str(waitForObjectExists(names.tvLog_0_2_QModelIndex).text))
    
    if (str(waitForObjectExists(names.date_Time_HeaderViewItem_2).text) == "Date\nTime" and
        str(waitForObjectExists(names.error_Code_HeaderViewItem).text) == "Error\nCode" and
        str(waitForObjectExists(names.error_Description_HeaderViewItem).text) == "Error Description" and
        str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text) == "12-09-26 09:32 AM" and
        str(waitForObjectExists(names.tvLog_0_1_QModelIndex).text) == "1215" and
        str(waitForObjectExists(names.tvLog_0_2_QModelIndex).text) == " Please restart the system. Contact manufacturer if the error persists."):
        test.passes("Confirmed that the program displays the system error event information correctly: Date/Time, Error Code, and Error Description.")
    else:
        test.fail("System error event information verification failed.")
        
    test.log("SVV TAG:GUI-UEV-003 Up and Down buttons on User Event Logs Screen")  
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_4))
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("Settings screen is displayed successfully.")
    else:
        test.fail("Settings screen is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 279, 85, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_16).text)

    if actual_title == "Settings > User Event Logs":
        test.passes("User Event Logs page title is displayed correctly.")
    else:
        test.fail("Incorrect page title. Expected: 'Settings > User Event Logs', Actual: '{}'".format(actual_title))
    """ Click Down Arrow and verify navigation to page 2"""
    clickButton(waitForObject(names.wdLogView_btDownArrow_WdPushButton))
    
    page = str(waitForObjectExists(names.wdLogView_lbPages_QLabel).text)
    
    if page == "2/24":
        test.passes("Down Arrow button works correctly. Log view moved to page 2/24.")
    else:
        test.fail("Down Arrow button failed. Expected page 2/24, but found: " + page)
    
    """Verify system error event information on page 2"""
    date_time = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
    error_code = str(waitForObjectExists(names.tvLog_0_1_QModelIndex).text)
    error_description = str(waitForObjectExists(names.tvLog_0_2_QModelIndex).text)
    
    test.log("Date/Time : " + date_time)
    test.log("Error Code : " + error_code)
    test.log("Error Description : " + error_description)
    
    if (str(waitForObjectExists(names.date_Time_HeaderViewItem_2).text) == "Date\nTime" and
        date_time == "12-09-26 08:18 AM" and
        str(waitForObjectExists(names.error_Code_HeaderViewItem).text) == "Error\nCode" and
        error_code == "1215" and
        str(waitForObjectExists(names.error_Description_HeaderViewItem).text) == "Error Description" and
        error_description == " Please restart the system. Contact manufacturer if the error persists."):
        test.passes("System error event information on page 2 is displayed correctly.")
    else:
        test.fail("System error event information verification failed on page 2.")
    
    """Click Up Arrow and verify navigation to page 1"""
    clickButton(waitForObject(names.wdLogView_btUpArrow_WdPushButton))

    page = str(waitForObjectExists(names.wdLogView_lbPages_QLabel).text)
    date_time = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
    error_code = str(waitForObjectExists(names.tvLog_0_1_QModelIndex).text)
    error_description = str(waitForObjectExists(names.tvLog_0_2_QModelIndex).text)
    
    test.log("Page : " + page)
    test.log("Date/Time : " + date_time)
    test.log("Error Code : " + error_code)
    test.log("Error Description : " + error_description)
    
    if (page == "1/24" and
        date_time == "12-09-26 09:32 AM" and
        error_code == "1215" and
        error_description == " Please restart the system. Contact manufacturer if the error persists."):
        test.passes("Up Arrow successfully navigates to the first page (1/24), and the first page log information is displayed correctly.")
    else:
        test.fail("Up Arrow navigation or first page log information verification failed.")
        
    test.log("SVV TAG:GUI-UEV-004 User event logs are listed in chronological order")    

    """Verify newest logs are displayed first"""
    date0 = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
    date1 = str(waitForObjectExists(names.tvLog_1_0_QModelIndex).text)
    date2 = str(waitForObjectExists(names.tvLog_2_0_QModelIndex).text)
    date3 = str(waitForObjectExists(names.tvLog_3_0_QModelIndex).text)
    date4 = str(waitForObjectExists(names.tvLog_4_0_QModelIndex).text)
    
    test.log("Newest log Date/Time : " + date0)
    
    if (date0 == "12-09-26 09:32 AM" and
        date1 == "12-09-26 09:32 AM" and
        date2 == "12-09-26 09:32 AM" and
        date3 == "12-09-26 09:32 AM" and
        date4 == "12-09-26 09:32 AM"):
        test.passes("User event logs display the newest entries first.")
    else:
        test.fail("User event logs are not displayed in the expected order.")
    
    """Navigate to the next log page"""
    clickButton(waitForObject(names.wdLogView_btDownArrow_WdPushButton))
    
    """Verify older logs"""
    date0 = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
    date1 = str(waitForObjectExists(names.tvLog_1_0_QModelIndex).text)
    date2 = str(waitForObjectExists(names.tvLog_2_0_QModelIndex).text)
    date3 = str(waitForObjectExists(names.tvLog_3_0_QModelIndex).text)
    date4 = str(waitForObjectExists(names.tvLog_4_0_QModelIndex).text)
    
    test.log("Next page log Date/Time : " + date0)
    
    if (date0 == "12-09-26 08:18 AM" and
        date1 == "12-09-26 08:18 AM" and
        date2 == "12-09-26 08:18 AM" and
        date3 == "12-09-26 08:18 AM" and
        date4 == "12-09-26 08:18 AM"):
        test.passes("Older user event logs are displayed after the newer logs.")
    else:
        test.fail("User event log chronological order verification failed.")
        
    test.log("SVV TAG:GUI-UEV-005 Export Logs to USB drive.")     
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_28), 103, 23, Qt.NoModifier, Qt.LeftButton)
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("Settings screen is displayed successfully.")
    else:
        test.fail("Settings screen is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 269, 28, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_16).text)

    if actual_title == "Settings > User Event Logs":
        test.passes("User Event Logs page title is displayed correctly.")
    else:
        test.fail("Incorrect page title. Expected: 'Settings > User Event Logs', Actual: '{}'".format(actual_title))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_13), 74, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_wdCentral_QFrame_8), 345, 6, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel_2).text), "Export Logs")
    actual_title = str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel_2).text)

    if actual_title == "Export Logs":
        test.passes("Export Logs popup is displayed correctly.")
    else:
        test.fail("Export Logs popup title verification failed. Actual title: " + actual_title)
    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Attach_USB_stick_and_hit_OK_div_QLabel).text), "<div style=\"line-height:130%\">Attach USB stick and hit OK.</div>")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_16), 139, 40, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_7).text), "Export to USB")
    popup_title = str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel_2).text)

    if popup_title == "Export Successful":
        test.passes("Export to USB success popup is displayed correctly.")
    else:
        test.fail("Export to USB success popup was not displayed. Actual title: " + popup_title)
    
    actual_message = str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Export_Failed_Ensure_USB_is_inserted_into_the_system_div_QLabel).text)

    if "Export Failed. Ensure USB is inserted into the system." in actual_message:
        test.passes("USB export failure popup is displayed because USB insertion is not supported in the emulator.")
        test.log("N/A: Unable to insert USB into the emulator. User event log export to USB cannot be verified.")
    else:
        test.fail("Expected USB export failure popup was not displayed.")
    
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_14), 104, 23, Qt.NoModifier, Qt.LeftButton)

    test.log("SVV TAG:GUI-UEV-006 Back and Home Buttons on the User Event Logs Screen.")
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_28), 94, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15), 75, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 130, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 113, 22, Qt.NoModifier, Qt.LeftButton)
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_16).text)

    if actual_title == "Settings > User Event Logs":
        test.passes("User Event Logs page title is displayed correctly.")
    else:
        test.fail("Incorrect page title. Expected: 'Settings > User Event Logs', Actual: '{}'".format(actual_title))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_29), 86, 19, Qt.NoModifier, Qt.LeftButton)
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_8).text) == "Home":
        test.passes("successfully navigates to the Home screen")
    else:
        test.fail("failed to navigate to the Home screen")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 57, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 61, 28, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_28), 139, 15, Qt.NoModifier, Qt.LeftButton)
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("successfully navigates back to the Settings page")
    else:
        test.fail("failed to navigate back to the Settings page")   
    
 
 
    
    
            
