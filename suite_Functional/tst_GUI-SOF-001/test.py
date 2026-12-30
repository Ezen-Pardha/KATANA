# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-SOF-001-GUI-SOF-003")
    test.log("SVV TAG:GUI-SOF-001 Software Version Button")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel), 145, 2, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    clickButton(waitForObject(names.frRightButtons_Settings_right_WdToolButton))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("Settings screen is displayed successfully.")
    else:
        test.fail("Settings screen is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 206, 24, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_26).text), "Settings > Software Version")

    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_26).text) == "Settings > Software Version":
        test.passes("Software Version screen is displayed successfully.")
    else:
        test.fail("Software Version screen is not displayed.")
        
    test.log("SVV TAG:GUI-SOF-002 Software Versions Screen Information")
    
   
    
    verify_version(names.softwareVersionScreen_text_QLabel,
               names.softwareVersionScreen_text_QLabel_2,
               "Controller MCU:", "1.4", "Controller MCU")

    verify_version(names.softwareVersionScreen_text_QLabel_3,
                   names.softwareVersionScreen_text_QLabel_4,
                   "Controller FPGA:", "1.2", "Controller FPGA")
    
    verify_version(names.softwareVersionScreen_text_QLabel_5,
                   names.softwareVersionScreen_text_QLabel_6,
                   "Laser Module MCU:", "58.2.1", "Laser Module MCU")
    
    verify_version(names.softwareVersionScreen_text_QLabel_7,
                   names.softwareVersionScreen_text_QLabel_8,
                   "Laser Module FPGA:", "8.20.1", "Laser Module FPGA")
    verify_version(names.softwareVersionScreen_text_QLabel_9,
               names.softwareVersionScreen_text_QLabel_10,
               "Safety Board MCU:", "1.3", "Safety Board MCU")

    verify_version(names.softwareVersionScreen_text_QLabel_11,
                   names.softwareVersionScreen_text_QLabel_12,
                   "Safety Board FPGA:", "1.3", "Safety Board FPGA")
    
    verify_version(names.softwareVersionScreen_text_QLabel_13,
                   names.softwareVersionScreen_text_QLabel_14,
                   "Optical Board MCU:", "1.6", "Optical Board MCU")
    
    verify_version(names.softwareVersionScreen_text_QLabel_15,
                   names.softwareVersionScreen_text_QLabel_16,
                   "Optical Board FPGA:", "1.5", "Optical Board FPGA")
    
    test.log("SVV TAG:GUI-SOF-003 Back and Home Buttons on the Software Versions screen.")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_27), 97, 11, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("Settings screen title is displayed correctly")
    else:
        test.fail("Settings screen title is not displayed correctly")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 203, 40, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_26).text), "Settings > Software Version")
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_26).text) == "Settings > Software Version":
        test.passes("Software Version screen title is displayed correctly")
    else:
        test.fail("Software Version screen title is not displayed correctly")
        
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_27))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_32))
  
    
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text) == "Home":
        test.passes("successfully navigates to the Home screen")
    else:
        test.fail("failed to navigate to the Home screen")

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 126, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 226, 29, Qt.NoModifier, Qt.LeftButton)
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_26).text) == "Settings > Software Version":
        test.passes("Settings > Software Version screen is displayed correctly")
    else:
        test.fail("Settings > Software Version screen title is incorrect")
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_9))

    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("successfully navigates back to the Settings page")
    else:
        test.fail("failed to navigate back to the Settings page")   
def verify_version(label_object, version_object, expected_label, expected_version, description):
    snooze(2)
    label = str(waitForObjectExists(label_object).text)
    version = str(waitForObjectExists(version_object).text)

    test.log(label + " " + version)

    if label == expected_label and version == expected_version:
        test.passes(description + " verification Passed")
    else:
        test.fail(description + " verification Failed. Expected: " +
                  expected_label + " " + expected_version +
                  ", Actual: " + label + " " + version)
    
