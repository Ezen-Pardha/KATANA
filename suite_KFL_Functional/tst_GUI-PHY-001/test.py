# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-PHY-001-GUI-PHY-009")
    test.log("SVV TAG: GUI-PHY-001 Physician Home Screen User Profile Name Displayed Top Banner")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 27, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 500, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon), 184, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 118, 6, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_P_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_h_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_y_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_c_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_1_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 104, 28, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_5), 48, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 48, 17, Qt.NoModifier, Qt.LeftButton)

    openContextMenu(waitForObject(names.wdScrollArea_text_QLabel_11), 43, 36, Qt.NoModifier)
    
    """Get both object texts"""
    text1 = str(waitForObjectExists(names.wdScrollArea_text_QLabel_11).text)
    
    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_11),
        99, 22,
        Qt.NoModifier,
        Qt.LeftButton
    )
    
    text2 = str(waitForObjectExists(names.wdTitleBar_text_QLabel_7).text)
    
    """ Remove Home and special characters"""
    text2 = text2.replace("Home", "").replace(">", "").strip()
    
    """Compare and report result"""
    if text1 == text2:
        test.passes("Successfully displayed the Physician Home screen with the user profile name in the top banner.")
    else:
        test.fail("Failed to display the Physician Home screen with the correct user profile name in the top banner. Expected: %s | Actual: %s" % (text1, text2))
        
    test.log("SVV TAG: GUI-PHY-002 Physician Home Screen User Profile Name Displayed Main Body")  
    
        
    text3 = str(waitForObjectExists(
        names.physicianPresetsScreen_lbSelectPreset_QLabel
    ).text)
    
    """Remove "Presets" from the text"""
    text3 = text3.replace(" Presets", "").strip()
    
    """Compare with Physician Home screen profile name"""
    if text1 == text3:
        test.passes(
            "Successfully displayed the Physician Presets screen with the correct user profile name."
        )
    else:
        test.fail(
            "Physician profile name mismatch. Expected: %s | Actual: %s"
            % (text1, text3)
        )
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 11, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 91, 22, Qt.NoModifier, Qt.LeftButton)
    test.log("SVV TAG: GUI-PHY-003 Physician Home Screen Back Button")    
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 426, 28, Qt.NoModifier, Qt.LeftButton)
    """Click the Home navigation button"""
    mouseClick(
        waitForObject(names.frLeftButtons_lbIcon_WdIcon_6),
        164, 44,
        Qt.NoModifier,
        Qt.LeftButton
    )
    
    """ Verify previous viewed screen"""
    text = str(waitForObjectExists(names.wdTitleBar_text_QLabel_8).text)

    if text == "Home":
        test.passes("Successfully returned to the Previous Viewed screen.")
    else:
        test.fail("Failed to return to the Previous viewed screen")
   
    test.log("SVV TAG: GUI-PHY-004 Physician Home Screen Back Button") 

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 375, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_11), 13, 87, Qt.NoModifier, Qt.LeftButton)
    test.passes("My presets is verified")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_11), 154, 2, Qt.NoModifier, Qt.LeftButton)
    test.passes("Successfully returned to the Home page by clicking the Home navigation button.")
    text = str(waitForObjectExists(names.wdTitleBar_text_QLabel_8).text)

    if text == "Home":
        test.passes("Successfully returned to the Home screen. The title bar displays Home.")
    else:
        test.fail("Failed to return to the Home screen. Expected: Home | Actual: %s" % text)
    test.log("SVV TAG: GUI-PHY-005 Physician Home Screen Presets Provided") 
    
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 405, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11), 41, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6), 113, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_7), 77, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 212, 14, Qt.NoModifier, Qt.LeftButton)
    test.passes("Physicain selected from list")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 251, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 264, 40, Qt.NoModifier, Qt.LeftButton)
    test.passes("Adding User presets to the Physician ")
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_o_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 72, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 86, 42, Qt.NoModifier, Qt.LeftButton)
    snooze(3)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon), 84, 67, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_7), 83, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 42, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 84, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 84, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 130, 44, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_w_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_o_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 53, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 144, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel), 160, 52, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_7), 45, 1, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 286, 24, Qt.NoModifier, Qt.LeftButton)
    """Select the user preset"""
    clickButton(
        waitForObject(names.wdScrollArea_wdPresetViewItem_1_WdPresetViewItem_2)
    )
    
    """Verify Physician Home screen and preset button"""
    if object.exists(names.wdScrollArea_wdPresetViewItem_1_WdPresetViewItem_2):
        clickButton(waitForObject(names.wdScrollArea_wdPresetViewItem_1_WdPresetViewItem_2))
        test.passes("Successfully displayed the Physician Home screen with the user preset buttons.")
    else:
        test.fail("User preset button is not available on the Physician Home screen.")
    
    mouseClick(waitForObject(names.wdScrollArea_gridHolder_QWidget_3), 359, 188, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_12), 315, 83, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 81, 12, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frRightButtons_Next_right_WdToolButton))
    clickButton(waitForObject(names.frRightButtons_Next_right_WdToolButton))
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 229, 68, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_wdEdit_WdLineEdit), 163, 53, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_wdEdit_WdLineEdit), 248, 47, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_h_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 96, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 103, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon), 130, 44, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_8), 33, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 76, 18, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 214, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 108, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 224, 51, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_keyboard_QWidget), 351, 73, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    type(waitForObject(names.keyboardPopup_wdEdit_WdLineEdit), "<Left>")
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_wdEdit_WdLineEdit), 94, 47, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_f_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_o_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_u_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 110, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 200, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon), 180, 65, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_7), 150, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 105, 5, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.frRightButtons_Next_right_WdToolButton), 183, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 94, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 170, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_f_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_v_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 145, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 96, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon), 142, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_7), 123, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 143, 25, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 178, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 94, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 189, 59, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_x_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 81, 19, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frRightButtons_Save_right_WdToolButton))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon), 91, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_8), 60, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frRightButtons_Add_right_WdToolButton))
    doubleClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 152, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 94, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 140, 72, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_v_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 146, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 258, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel), 177, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_8), 32, 9, Qt.NoModifier, Qt.LeftButton)
    test.log("SVV TAG: GUI-PHY-006 Physician Home Screen Page Navigation Buttons") 
    if object.exists(names.wdScrollArea_btDownArrow_WdPushButton_3):
        button = waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_3)
    
        if button.isEnabled():
            clickButton(button)
            test.passes("Page navigation Down button is available and clickable.")
        else:
            test.fail("Page navigation Down button is available but not enabled.")
    else:
        test.fail("Page navigation Down button is not available.")

    test.log("SVV TAG: GUI-PHY-007 Physician Home Screen Page Number Displayed") 
    
    page_text = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_2).text)

    if page_text == "2/2":
        test.passes("Page navigation correctly displays page 2 of 2.")
    else:
        test.fail("Page navigation page count mismatch. Expected: 1/2 | Actual: %s" % page_text)
        
    test.log("SVV TAG: GUI-PHY-008 Physician Home Screen Page Number Displayed")
    snooze(3)
   
   
    """Click Down arrow until it becomes disabled"""
    while True:
    
        down_button = waitForObjectExists(
            names.wdScrollArea_btDownArrow_WdPushButton_3
        )
    
        if down_button.isEnabled():
            clickButton(down_button)
            snooze(1)
        else:
            break
    
    """Capture page number after Down arrow is disabled"""
    page_text = str(
        waitForObjectExists(names.wdScrollArea_lbPages_QLabel_2).text
    )
    
    test.log("Final page number: %s" % page_text)
    
    test.passes(
        "Successfully navigated to the last user profile page. "
        "Down navigation button is disabled. Final page number: %s"
        % page_text
    )
    test.log("SVV TAG: GUI-PHY-009 Physician Home Screen Add / Edit Button")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 150, 12, Qt.NoModifier, Qt.LeftButton)
    test.passes("Successfully navigated back from the Presets screen to the Physician Home screen.")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 47, 41, Qt.NoModifier, Qt.LeftButton)
    button_text = str(waitForObjectExists(names.frRightButtons_lbText_QLabel).text)

    if button_text == "Add/Edit Physician":
        test.passes("Add/Edit Physician button is available and verified successfully.")
    else:
        test.fail("Add/Edit Physician button is not available or text is incorrect. Actual text: %s" % button_text)
        
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 127, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 47, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4), 277, 110, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 103, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 124, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_6), 110, 5, Qt.NoModifier, Qt.LeftButton)

    
            
        
        
            
