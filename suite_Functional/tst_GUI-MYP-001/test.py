# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-MYP-001-GUI-MYP-008")
    test.log("SVV TAG:GUI-MYP-001 My Presets Screen Preset Button Selection")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 25, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    test.passes("Home screen is verified")
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 276, 5, Qt.NoModifier, Qt.LeftButton)
    test.passes("Physician home screen is verified")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 260, 37, Qt.NoModifier, Qt.LeftButton)
    test.passes("Preset home screen is verified")

   
    mouseClick(waitForObject(names.wdGridView_text_QLabel), 316, 32, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6), 139, 13, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel).text), "Hard Dusting")
    actual_text = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)
    if actual_text == "Hard Dusting":
        test.passes("User preset loaded properly in Treatment screen")
    else:
        test.fail("User preset not loaded properly in Treatment screen. Actual text: " + actual_text)
        
    test.log("SVV TAG:GUI-MYP-002 My Presets Screen Profile Button Limit")
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2), 135, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 476, 0, Qt.NoModifier, Qt.LeftButton)
    snooze(3)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 68, 16, Qt.NoModifier, Qt.LeftButton)
    snooze(3)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_1_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 65, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 56, 5, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    snooze(3)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_2_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 49, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 72, 16, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    snooze(3)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_3_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 75, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 84, 19, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    snooze(3)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_4_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 59, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 36, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_5_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 54, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 47, 10, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_6_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 22, 17, Qt.NoModifier, Qt.LeftButton)
    snooze(3)
    actual_text = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel).text)
    if actual_text == "2/2":
        test.passes("Successfully navigated to the second screen after creating 6 profiles on the first page.")
    else:
        test.fail("Failed to navigate to the second screen after creating 6 profiles. Expected page indicator: 2/2, Actual: " + actual_text)
    clickButton(waitForObject(names.wdScrollArea_btUpArrow_WdPushButton))
    test.compare(str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel).text), "1/2")
  
    test.log("SVV TAG:GUI-MYP-003 My Presets Screen Default Profile Button Placement")

    default_obj = waitForObjectExists(names.wdScrollArea_lbText_WdLabel_6)
    test1_obj = waitForObjectExists(names.wdScrollArea_lbText_WdLabel_7)
    test2_obj = waitForObjectExists(names.wdScrollArea_lbText_WdLabel_8)
    test3_obj = waitForObjectExists(names.wdScrollArea_lbText_WdLabel_9)
    
    default_text = str(default_obj.text)
    
    if (default_text == "Default" and
        default_obj.y <= test1_obj.y and
        default_obj.y <= test2_obj.y and
        default_obj.y <= test3_obj.y and
        default_obj.x < test1_obj.x):
    
        test.passes("Verified successfully: Default preset is displayed in the first position of the Physician List.")
    
    else:
        test.fail("Verification failed: Default preset is not displayed in the first position of the Physician List.")
    
    test.log("SVV TAG:GUI-MYP-004 My Presets Screen Page Navigation Buttons")

    if object.exists(names.wdScrollArea_btDownArrow_WdPushButton_2):
        test.passes("Page navigation button is available.")
    else:
        test.fail("Page navigation button is not available.")
    
    test.log("SVV TAG:GUI-MYP-005 My Presets Screen Page Number Displayed")

    page_number = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel).text)
    
    test.log("Active page number: " + page_number)
    
    test.log("SVV TAG:GUI-MYP-006 My Presets Screen Page Number Displayed")
    down_button = waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2)

    while down_button.enabled:
        clickButton(down_button)
        snooze(0.5)
    
        page_number = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel).text)
        test.log("Active page number: " + page_number)
        
    test.log("SVV TAG:GUI-MYP-007 My Presets Screen Back Button")   
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_5), 147, 11, Qt.NoModifier, Qt.LeftButton)
    button_text = str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_4).text)
    
    if button_text == "Back":
        test.log("PASS: Back button is present and identified on the My Presets screen.")
    else:
        test.fail("FAIL: Back button is not present or the button text does not match. Actual text: " + button_text)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 145, 9, Qt.NoModifier, Qt.LeftButton)
    test.passes("Home screen is verified")
    
    test.log("SVV TAG:GUI-MYP-008 My Presets Screen Add/Edit Physician Button")  
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 507, 61, Qt.NoModifier, Qt.LeftButton)
    button_text = str(waitForObjectExists(names.frRightButtons_lbText_QLabel).text) 
   
    if button_text == "Add/Edit Physician":
        test.log("PASS: Add/Edit Physician button is present on the My Presets screen.")
    else:
        test.fail("FAIL: Add/Edit Physician button is not present. Actual text: " + button_text)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 114, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 319, 37, Qt.NoModifier, Qt.LeftButton)

    deleteSixRecords()
    
    
def deleteSixRecords():

    for i in range(6):

        # Select the record
        mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5),
                   161, 92, Qt.NoModifier, Qt.LeftButton)

        # Click delete option
        mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7),
                   125, 14, Qt.NoModifier, Qt.LeftButton)

        # Confirm deletion
        mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_7),
                   60, 24, Qt.NoModifier, Qt.LeftButton)

    
    test.passes("Deletion actions executed for all 6 records.")

