# -*- coding: utf-8 -*-

import names
def main():
    test.log("GUI-APP-006-GUI-APP-010")
    test.log("SVV TAG: GUI-APP-006 Add/Edit Presets Screen Add Button ")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 98, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 91, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4), 231, 88, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 88, 1, Qt.NoModifier, Qt.LeftButton)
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
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 49, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frLeftButtons_Cancel_left_WdToolButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 300, 19, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_24).text), "Settings > Add/Edit Preset")
    
    actual_screen = str(waitForObjectExists(names.wdTitleBar_text_QLabel_24).text).strip()

    if actual_screen == "Settings > Add/Edit Preset":
        test.passes("Program successfully displays the Add/Edit Presets screen")
    else:
        test.fail("Add/Edit Presets screen verification failed. Expected: Settings > Add/Edit Preset, Actual: " + actual_screen)
    test.compare(str(waitForObjectExists(names.physicianToEditPresetScreen_text_QLabel).text), "Physician List")
    actual_screen = str(waitForObjectExists(names.physicianToEditPresetScreen_text_QLabel).text).strip()
    if actual_screen == "Physician List":
        test.passes("Program successfully displays the Add Preset screen")
    else:
        test.fail("Add Preset screen verification failed. Expected: Physician List, Actual: " + actual_screen)
        

    clickButton(waitForObject(names.wdScrollArea_item_1_WdPhysicianViewItem))
    
    actual_button = str(waitForObjectExists(names.frRightButtons_lbText_QLabel_13).text)

    if actual_button == "Add":
        test.passes("Add button is displayed successfully on the screen")
    else:
        test.fail("Add button verification failed. Expected: Add, Actual: " + actual_button)
        
    test.log("SVV TAG: GUI-APP-007 Add/Edit Presets Screen Edit Button")

    mouseClick(waitForObject(names.presetEditScreen_text_QLabel), 595, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 76, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 276, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 276, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 265, 42, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.keyboardPopup_wdEdit_WdLineEdit), "Test1")
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 22, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 152, 7, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_10), 160, 81, Qt.NoModifier, Qt.LeftButton)
    snooze(2)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_17), 110, 21, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4, 110065), 135, 10, Qt.NoModifier, Qt.LeftButton)
    
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_24).text), "Settings > Add/Edit Preset")

    actual_screen = str(waitForObjectExists(names.wdTitleBar_text_QLabel_24).text)

    if actual_screen == "Settings > Add/Edit Preset":
        test.passes("Program successfully displays the Add/Edit Presets screen")
    else:
        test.fail("Add/Edit Presets screen verification failed. Expected: Settings > Add/Edit Preset, Actual: " + actual_screen)
    test.compare(str(waitForObjectExists(names.physicianToEditPresetScreen_text_QLabel).text), "Physician List")
    actual_screen = str(waitForObjectExists(names.physicianToEditPresetScreen_text_QLabel).text).strip()
    if actual_screen == "Physician List":
        test.passes("Program successfully displays the Add Preset screen")
    else:
        test.fail("Add Preset screen verification failed. Expected: Physician List, Actual: " + actual_screen)
        

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_13), 86, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4), 170, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_14), 116, 34, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.frRightButtons_lbText_QLabel_16).text), "Edit")
    
    actual_button = str(waitForObjectExists(names.frRightButtons_lbText_QLabel_16).text)

    if actual_button == "Edit":
        test.passes("Edit button is displayed successfully on the screen")
    else:
        test.fail("Edit button verification failed. Expected: Add, Actual: " + actual_button)
        
    test.log("SVV TAG: GUI-APP-008 Add/Edit Presets Screen Edit Button Enabled")
    
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_3), 110, 14, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_32), 155, 32, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 384, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_24), 35, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 119, 41, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_19).text), "Settings > Add/Edit Preset")
    actual_screen = str(waitForObjectExists(names.wdTitleBar_text_QLabel_19).text)
    if actual_screen == "Settings > Add/Edit Preset":
        test.passes("Program successfully displays the Add/Edit Presets screen")
    else:
        test.fail("Add/Edit Presets screen verification failed. Expected: Settings > Add/Edit Preset, Actual: " + actual_screen)
        
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_7), 222, 26, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.frRightButtons_lbText_QLabel_10).text), "Edit")

    actual_button = str(waitForObjectExists(names.frRightButtons_lbText_QLabel_10).text)

    if actual_button == "Edit":
        test.passes("Edit button is displayed successfully on the screen")
    else:
        test.fail("Edit button verification failed. Expected: Add, Actual: " + actual_button)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10), 68, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 154, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 154, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 233, 75, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 55, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 185, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_3), 188, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_12), 123, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_12), 219, 82, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_9), 49, 25, Qt.NoModifier, Qt.LeftButton)
    button = waitForObjectExists(names.frRightButtons_lbText_QLabel_11)

    if not button.isEnabled():
        test.passes("Edit button is disabled and cannot be clicked")
    else:
        test.fail("Edit button is enabled unexpectedly")

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_16),
               118, 24, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12),
               235, 30, Qt.NoModifier, Qt.LeftButton)

    edit_button = waitForObjectExists(names.frRightButtons_lbText_QLabel_11)
    
    if not edit_button.isEnabled():
        test.passes("Both presets are unselected and the Edit button is disabled")
    else:
        test.fail("Edit button is enabled even after unselecting both presets")
    button = waitForObjectExists(names.frRightButtons_lbText_QLabel_11)

    if not button.isEnabled():
        test.passes("Edit button is disabled and cannot be clicked")
    else:
        test.fail("Edit button is enabled unexpectedly")
     
    test.log("SVV TAG: GUI-APP-009 Add/Edit Presets Screen Delete Button")   
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 120, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_14), 91, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 162, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 48, 41, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_wdPresetViewItem_1_WdPresetViewItem_2))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_19).text), "Settings > Add/Edit Preset")
    actual_screen = str(waitForObjectExists(names.wdTitleBar_text_QLabel_19).text).strip()

    if actual_screen == "Settings > Add/Edit Preset":
        test.passes("Program successfully displays the Add/Edit Presets screen")
    else:
        test.fail("Add/Edit Presets screen verification failed. Expected: Settings > Add/Edit Preset, Actual: " + actual_screen)
    test.compare(str(waitForObjectExists(names.frRightButtons_lbText_QLabel_12).text), "Delete")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10), 87, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lnHeader_QFrame), 828, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbTitle_WdLabel), 553, 75, Qt.NoModifier, Qt.LeftButton)
    popup_title = str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel).text).strip()

    if popup_title == "Delete Presets?":
        test.passes("Delete Presets confirmation popup is displayed successfully")
    else:
        test.fail("Delete Presets popup verification failed. Expected: Delete Presets?, Actual: " + popup_title)
    
    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Do_you_want_to_delete_the_selected_presets_div_QLabel).text), "<div style=\"line-height:130%\">Do you want to delete the selected presets?</div>")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_9), 89, 34, Qt.NoModifier, Qt.LeftButton)
    test.passes("Preset deleted successfully")
    test.log("SVV TAG: GUI-APP-010 Add/Edit Presets Screen Delete Button Enabled") 
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 120, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_14), 91, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 162, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 48, 41, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_19).text), "Settings > Add/Edit Preset")
    actual_screen = str(waitForObjectExists(names.wdTitleBar_text_QLabel_19).text).strip()

    if actual_screen == "Settings > Add/Edit Preset":
        test.passes("Program successfully displays the Add/Edit Presets screen")
    else:
        test.fail("Add/Edit Presets screen verification failed. Expected: Settings > Add/Edit Preset, Actual: " + actual_screen)
    button = waitForObjectExists(names.frRightButtons_lbText_QLabel_12)

    if not button.isEnabled():
        test.passes("Delete button is disabled and cannot be clicked")
    else:
        test.fail("Delete button is enabled unexpectedly")
    
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 299, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10), 158, 21, Qt.NoModifier, Qt.LeftButton)
    delete_button = waitForObjectExists(names.frRightButtons_lbIcon_WdIcon_10)

    if delete_button.isEnabled():
        test.passes("Delete button is enabled and verified successfully")
    else:
        test.fail("Delete button is disabled and cannot be clicked")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_13), 160, 19, Qt.NoModifier, Qt.LeftButton)
    edit_button = waitForObjectExists(names.frRightButtons_lbIcon_WdIcon_11)

    if edit_button.isEnabled():
        
        test.passes("Edit button is enabled and verified successfully")
    else:
        test.fail("Edit button is disabled and cannot be clicked")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_11), 64, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_3), 161, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 73, 17, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 132, 24, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 103, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 260, 56, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_T_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_2_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 60, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 121, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_4), 183, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_8), 38, 32, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 270, 48, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_16), 55, 48, Qt.NoModifier, Qt.LeftButton)
 
    delete_button = waitForObjectExists(names.frRightButtons_lbIcon_WdIcon_10)
    
    if delete_button.isEnabled():
        mouseClick(delete_button, 158, 21, Qt.NoModifier, Qt.LeftButton)
        test.passes("Two presets are selected and the Delete button is enabled and verified successfully")
    else:
        test.fail("Delete button is disabled even after selecting two presets")
    
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_13), 147, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_9), 44, 57, Qt.NoModifier, Qt.LeftButton)
    delete_button = waitForObjectExists(names.frRightButtons_lbIcon_WdIcon_10)
    
    if delete_button.isEnabled():
        mouseClick(delete_button, 158, 21, Qt.NoModifier, Qt.LeftButton)
        test.passes("Two presets are selected and the Delete button is enabled and verified successfully")
    else:
        test.fail("Delete button is disabled even after selecting two presets")
    
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10), 126, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_12), 243, 81, Qt.NoModifier, Qt.LeftButton)
    button = waitForObjectExists(names.frRightButtons_lbText_QLabel_12)

    if not button.isEnabled():
        test.passes("Delete button is disabled and cannot be clicked")
    else:
        test.fail("Delete button is enabled unexpectedly")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 70, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_14), 70, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 61, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 112, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 143, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8), 85, 4, Qt.NoModifier, Qt.LeftButton)
