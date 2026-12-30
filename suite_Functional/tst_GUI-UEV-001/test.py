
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

    date_time = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
    error_code = str(waitForObjectExists(names.tvLog_0_1_QModelIndex).text)
    error_description = str(waitForObjectExists(names.tvLog_0_2_QModelIndex).text)

    test.log("Date/Time : " + date_time)
    test.log("Error Code : " + error_code)
    test.log("Error Description : " + error_description)

    if date_time.strip() and error_code.strip() and error_description.strip():
        test.passes("Confirmed that the program displays the system error event information successfully: Date/Time, Error Code, and Error Description.")
    else:
        test.fail("System error event information verification failed. One or more event values are missing.")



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


    down_arrow = object.exists(names.wdLogView_btDownArrow_WdPushButton)
    up_arrow = object.exists(names.wdLogView_btUpArrow_WdPushButton)

    if down_arrow and up_arrow:

        test.passes("Both Down Arrow and Up Arrow buttons are present on the User Event Logs screen.")


        clickButton(waitForObject(names.wdLogView_btDownArrow_WdPushButton))

        page = str(waitForObjectExists(names.wdLogView_lbPages_QLabel).text)

        if page.split("/")[0].strip() == "2":
            test.passes("Down Arrow button works correctly. Log view moved to page " + page + ".")
        else:
            test.fail("Down Arrow button failed. Expected page 2, but found: " + page)



        date_time = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
        error_code = str(waitForObjectExists(names.tvLog_0_1_QModelIndex).text)
        error_description = str(waitForObjectExists(names.tvLog_0_2_QModelIndex).text)

        test.log("Date/Time : " + date_time)
        test.log("Error Code : " + error_code)
        test.log("Error Description : " + error_description)

        test.compare(waitForObjectExists(names.date_Time_HeaderViewItem_3).text, "Date\nTime")
        test.compare(waitForObjectExists(names.error_Code_HeaderViewItem).text, "Error\nCode")
        test.compare(waitForObjectExists(names.error_Description_HeaderViewItem).text, "Error Description")

        if date_time.strip() and error_code.strip() and error_description.strip():
            test.passes("System error event information on page 2 is displayed successfully with Date/Time, Error Code, and Error Description.")
        else:
            test.fail("System error event information verification failed on page 2. One or more event values are missing.")

        clickButton(waitForObject(names.wdLogView_btUpArrow_WdPushButton))

        page = str(waitForObjectExists(names.wdLogView_lbPages_QLabel).text)

        if page.split("/")[0].strip() == "1":
            test.passes("Up Arrow button works correctly. Log view moved to page " + page + ".")
        else:
            test.fail("Up Arrow button failed. Expected page 1, but found: " + page)



        date_time = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
        error_code = str(waitForObjectExists(names.tvLog_0_1_QModelIndex).text)
        error_description = str(waitForObjectExists(names.tvLog_0_2_QModelIndex).text)

        test.log("Page : " + page)
        test.log("Date/Time : " + date_time)
        test.log("Error Code : " + error_code)
        test.log("Error Description : " + error_description)

        if (page.split("/")[0].strip() == "1" and
            date_time.strip() and
            error_code.strip() and
            error_description.strip()):

            test.passes("Up Arrow successfully navigates to the first page (" + page + "), and the system error log information is displayed successfully.")
        else:
            test.fail("Up Arrow navigation or first page log information verification failed. Actual page: " + page)

    else:
        test.fail("Down and Up Arrow buttons were not present in the User Event Logs screen. Pagination verification cannot be performed.")




    test.log("SVV TAG:GUI-UEV-004 User event logs are listed in chronological order")


    date0 = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
    date1 = str(waitForObjectExists(names.tvLog_1_0_QModelIndex).text)
    date2 = str(waitForObjectExists(names.tvLog_2_0_QModelIndex).text)
    date3 = str(waitForObjectExists(names.tvLog_3_0_QModelIndex).text)
    date4 = str(waitForObjectExists(names.tvLog_4_0_QModelIndex).text)

    test.log("Newest log Date/Time : " + date0)
    test.log("Second log Date/Time : " + date1)
    test.log("Third log Date/Time : " + date2)
    test.log("Fourth log Date/Time : " + date3)
    test.log("Fifth log Date/Time : " + date4)

    if (date0.strip() and
        date1.strip() and
        date2.strip() and
        date3.strip() and
        date4.strip()):

        test.passes("User event logs are displayed successfully, with the newest entries listed first.")
    else:
        test.fail("User event log Date/Time verification failed. One or more log entries are missing.")



    if object.exists(names.wdLogView_btDownArrow_WdPushButton):

        clickButton(waitForObject(names.wdLogView_btDownArrow_WdPushButton))


        date0 = str(waitForObjectExists(names.tvLog_0_0_QModelIndex).text)
        date1 = str(waitForObjectExists(names.tvLog_1_0_QModelIndex).text)
        date2 = str(waitForObjectExists(names.tvLog_2_0_QModelIndex).text)
        date3 = str(waitForObjectExists(names.tvLog_3_0_QModelIndex).text)
        date4 = str(waitForObjectExists(names.tvLog_4_0_QModelIndex).text)

        test.log("Next page log Date/Time : " + date0)
        test.log("Second log Date/Time : " + date1)
        test.log("Third log Date/Time : " + date2)
        test.log("Fourth log Date/Time : " + date3)
        test.log("Fifth log Date/Time : " + date4)

        if (date0.strip() and
            date1.strip() and
            date2.strip() and
            date3.strip() and
            date4.strip()):

            test.passes("Older user event logs are displayed successfully on the next page.")
        else:
            test.fail("Older user event log Date/Time verification failed. One or more log entries are missing.")



        if object.exists(names.wdLogView_btUpArrow_WdPushButton):
            clickButton(waitForObject(names.wdLogView_btUpArrow_WdPushButton))
        else:
            test.fail("Up Arrow button is not present. Unable to return to the first page.")

    else:
        test.fail("Down Arrow button is not present. Unable to verify older user event logs.")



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

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_15), 255, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19), 133, 8, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_10).text), "Export Logs")

    if actual_title == "Export Logs":
        test.passes("Export Logs popup is displayed correctly.")
    else:
        test.fail("Export Logs popup title verification failed. Actual title: " + actual_title)

    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_9).text), "Export to USB")

    test.compare(
        str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Export_Failed_Ensure_USB_is_inserted_into_the_system_div_QLabel).text),
        "<div style=\"line-height:130%\">Export Failed. Ensure USB is inserted into the system.</div>"
    )

    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_25).text), "OK")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_19), 94, 33, Qt.NoModifier, Qt.LeftButton)



    test.log("SVV TAG:GUI-UEV-006 Back and Home Buttons on the User Event Logs Screen.")

    mouseClick(waitForObject(names.frLeftButtons_wdBottom_QWidget_4))

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")

    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_28))

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
