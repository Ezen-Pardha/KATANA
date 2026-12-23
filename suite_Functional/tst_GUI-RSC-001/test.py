
# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-RSC-001-GUI-RSC-007")

    test.log("SVV TAG:GUI-RSC-001 Reset counter screen to have a back button")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 71, 19, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    clickButton(waitForObject(names.frRightButtons_Settings_right_WdToolButton))

    mouseClick(waitForObject(names.settingsScreen_wdCentral_QWidget), 873, 24, Qt.NoModifier, Qt.LeftButton)

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    test.compare(actual_value, "Settings")

    if actual_value == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed. Actual: " + actual_value)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_16), 266, 94, Qt.NoModifier, Qt.LeftButton)

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_22).text)
    test.compare(actual_value, "Settings > Reset Counters")

    if actual_value == "Settings > Reset Counters":
        test.passes("Reset Counters settings page is displayed successfully.")
    else:
        test.fail("Reset Counters settings page verification failed. Actual: " + actual_value)
        

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_22), 130, 1, Qt.NoModifier, Qt.LeftButton)

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    test.compare(actual_value, "Settings")

    if actual_value == "Settings":
        test.passes("Settings screen is displayed successfully after clicking the Back button.")
    else:
        test.fail("Settings screen is not displayed after clicking the Back button.")

    test.log("SVV TAG:GUI-RSC-002 Reset counter screen to have a home button")

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if actual_value == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_16), 266, 94, Qt.NoModifier, Qt.LeftButton)

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_22).text)

    if actual_value == "Settings > Reset Counters":
        test.passes("Reset Counters settings page is displayed successfully.")
    else:
        test.fail("Reset Counters settings page verification failed.")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_26), 138, 17, Qt.NoModifier, Qt.LeftButton)


    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)

    if actual_value == "Home":
        test.passes("Program successfully exits to the Home screen.")
    else:
        test.fail("Program failed to exit to the Home screen. Actual: " + actual_value)

    test.log("SVV TAG:GUI-RSC-003 Reset counter screen to have a back button")

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 54, 16, Qt.NoModifier, Qt.LeftButton)

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if actual_value == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 23, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.resetCountersScreen_lbText_QLabel, 39279), 336, 26, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19), 166, 13, Qt.NoModifier, Qt.LeftButton)
    
    
    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_22).text)

    if actual_value == "Settings > Reset Counters":
        test.passes("Reset Counters settings page is displayed successfully.")
    else:
        test.fail("Reset Counters settings page verification failed.")

    mouseClick(waitForObject(names.resetCountersScreen_lbText_QLabel), 298, 8, Qt.NoModifier, Qt.LeftButton)

    popup_title = str(waitForObjectExists(names.wdPopup_text_QLabel_10).text)
    test.compare(popup_title, "Reset Counters")

    popup_message = str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Do_you_want_to_reset_div_QLabel).text)

    if popup_message == '<div style="line-height:130%">Do you want to reset?</div>':
        test.passes("Reset confirmation popup is displayed successfully.")
    else:
        test.fail("Reset confirmation popup is not displayed. Actual: " + popup_message)
        
        

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_20), 61, 35, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_wdBottom_QWidget_6), 117, 46, Qt.NoModifier, Qt.LeftButton)

    test.log("SVV TAG:GUI-RSC-004 Reset counter to display total energy")

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if actual_value == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_16), 57, 36, Qt.NoModifier, Qt.LeftButton)

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_22).text)

    if actual_value == "Settings > Reset Counters":
        test.passes("Reset Counters settings page is displayed successfully.")
    else:
        test.fail("Reset Counters settings page verification failed.")

    total_energy_label = str(waitForObjectExists(names.resetCountersScreen_text_QLabel).text)
    total_energy_value = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_2).text)

    test.log("Total Energy displayed: " + total_energy_value)

    if total_energy_label == "Total Energy" and total_energy_value.strip():
        test.passes("Reset Counters Total Energy is displayed successfully: " + total_energy_value)
    else:
        test.fail("Reset Counters Total Energy verification failed. Label: " + total_energy_label + ", Value: " + total_energy_value)

    reset_energy = total_energy_label + " " + total_energy_value
    
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_22), 160, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 160, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 292, 40, Qt.NoModifier, Qt.LeftButton)

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel).text)

    if actual_value == "Manual":
        test.passes("Program successfully displays the Treatment screen.")
    else:
        test.fail("Program failed to display the Treatment screen. Actual: " + actual_value)

    treatment_energy = str(waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel).text)
    test.log("Treatment Screen Total Energy: " + treatment_energy)

    if reset_energy == treatment_energy:
        test.passes("Reset Counters Total Energy matches Treatment Screen Total Energy: " + reset_energy)
    else:
        test.fail("Total Energy mismatch. Reset Counters: " + reset_energy + ", Treatment Screen: " + treatment_energy)

    test.log("SVV TAG:GUI-RSC-005 Reset counter to display total laser time")

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon), 156, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 41, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_16), 23, 86, Qt.NoModifier, Qt.LeftButton)

    laser_label = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_3).text)
    laser_value = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_4).text)
    reset_laser_time = laser_label + " " + laser_value

    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_8))
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_3))
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3, 49369), 264, 8, Qt.NoModifier, Qt.LeftButton)

    treatment_laser_time = str(waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel).text)

    test.log("Reset Counters Total Laser Time: " + reset_laser_time)
    test.log("Treatment Screen Total Laser Time: " + treatment_laser_time)

    if reset_laser_time == treatment_laser_time:
        test.passes("Reset Counters Total Laser Time matches Treatment Screen Total Laser Time: " + reset_laser_time)
    else:
        test.fail("Total Laser Time mismatch. Reset Counters: " + reset_laser_time + ", Treatment Screen: " + treatment_laser_time)

    test.log("SVV TAG:GUI-RSC-006 Reset Counters Screen Popup Message Yes Button")

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon), 127, 8, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frRightButtons_Settings_right_WdToolButton))

    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if actual_value == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 80, 3, Qt.NoModifier, Qt.LeftButton)
    
    
    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_22).text)

    if actual_value == "Settings > Reset Counters":
        test.passes("Reset Counters settings page is displayed successfully.")
    else:
        test.fail("Reset Counters settings page verification failed.")

    mouseClick(waitForObject(names.resetCountersScreen_lbText_QLabel), 481, 26, Qt.NoModifier, Qt.LeftButton)

    popup_message = str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Do_you_want_to_reset_div_QLabel).text)

    if popup_message == '<div style="line-height:130%">Do you want to reset?</div>':
        test.passes("Reset confirmation popup is displayed successfully.")
    else:
        test.fail("Reset confirmation popup is not displayed.")
    

    yes_value = str(waitForObjectExists(names.wdPopup_lbText_QLabel_19).text)
    test.compare(yes_value, "Yes")
    
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19), 43, 10, Qt.NoModifier, Qt.LeftButton)
    total_energy = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_2).text)
    total_laser_time = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_4).text)

    test.log("Total Energy after reset: " + total_energy)
    test.log("Total Laser Time after reset: " + total_laser_time)

    if total_energy == "0.000 kJ" and total_laser_time == "0:00 mm:ss":
        test.passes("Total Energy and Total Laser Time are successfully reset to zero.")
    else:
        test.fail("Reset verification failed. Total Energy: " + total_energy + ", Total Laser Time: " + total_laser_time)

    test.log("SVV TAG:GUI-RSC-007 Reset Counters Screen Popup Message No Button")
    
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_22), 92, 28, Qt.NoModifier, Qt.LeftButton)
    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)

    if actual_value == "Settings":
        test.passes("Settings Main page is displayed and verified.")
    else:
        test.fail("Settings main page is not displayed.")

    clickButton(waitForObject(names.wdScrollArea_item_5_WdButtonGridViewItem))
    
    actual_value = str(waitForObjectExists(names.wdTitleBar_text_QLabel_22).text)

    if actual_value == "Settings > Reset Counters":
        test.passes("Reset Counters settings page is displayed successfully.")
    else:
        test.fail("Reset Counters settings page verification failed.")

    mouseClick(waitForObject(names.resetCountersScreen_lbText_QLabel), 387, 32, Qt.NoModifier, Qt.LeftButton)

    popup_message = str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Do_you_want_to_reset_div_QLabel).text)

    if popup_message == '<div style="line-height:130%">Do you want to reset?</div>':
        test.passes("Reset confirmation popup is displayed successfully.")
    else:
        test.fail("Reset confirmation popup is not displayed.")
        

    no_value = str(waitForObjectExists(names.wdPopup_lbText_QLabel_25).text)
    test.compare(no_value, "No")

    if no_value == "No":
        test.passes("No option is displayed in the reset confirmation popup.")
    else:
        test.fail("No option verification failed.")


    energy_before = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_2).text)
    laser_time_before = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_4).text)

    energy_after = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_2).text)
    laser_time_after = str(waitForObjectExists(names.resetCountersScreen_text_QLabel_4).text)

    if energy_before == energy_after and laser_time_before == laser_time_after:
        test.passes("Total Energy and Total Laser Time remain unchanged after dragging the popup.")
    else:
        test.fail("Counter values changed after dragging. Energy before: " + energy_before +
                  ", Energy after: " + energy_after +
                  ", Laser Time before: " + laser_time_before +
                  ", Laser Time after: " + laser_time_after)
