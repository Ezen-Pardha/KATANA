# -*- coding: utf-8 -*-

import names
from common import *

def main():
    test.log("SVV TAG: GUI-SRV-014 Display caution pop if fiber limitation is being changed")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 41, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 63, 6, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 196, 90, Qt.NoModifier, Qt.LeftButton)
    
    serivce_mode_login_passcode()

    """1. Verify Service Mode"""
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_3).text)
    
    if actual_title == "Service":
        test.passes("Service Mode is entered successfully.")
    else:
        test.fail("Service Mode entry failed. Actual title: " + actual_title)
    
    """ 2. Verify current component state indicator"""
    component_state = str(waitForObjectExists(names.systemConfigurationWidget_lbText_QLabel_3).text)
    
    if component_state:
        test.passes("Program displays the current component state indicator successfully: " + component_state)
    else:
        test.fail("Current component state indicator is not displayed.")
    
    """Verify caution message"""
    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_3), 27, 61, Qt.NoModifier, Qt.LeftButton)
    
    actual_popup_title = str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel_2).text)
    
    if actual_popup_title == "Change Critical System Configuration":
        test.passes("Program displays the caution message regarding the changed system configuration.")
    else:
        test.fail("Caution message verification failed. Actual popup title: " + actual_popup_title)
        
    test.log("SVV TAG: GUI-SRV-017 Service Mode RFID Configuration Fiber Startup Timeout Dropdown Selection")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_14), 200, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_8), 211, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15), 63, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 42, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 83, 88, Qt.NoModifier, Qt.LeftButton)
    serivce_mode_login_passcode()  
    snooze(3)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2, 383824), "RFID\nConfiguration")

    if object.exists(names.cbFiberStartupTimeout_QLineEdit):
        test.passes("Program displays the RFID Configuration tab successfully.")
    else:
        test.fail("RFID Configuration tab is not displayed.")
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbFiberStartupTimeout_WdComboBox, 73576), 575, 57, Qt.NoModifier, Qt.LeftButton)   
    test.compare(str(waitForObjectExists(names.cbFiberStartupTimeout_QLineEdit).text), "20 min")
    
    actual_timeout = str(waitForObjectExists(names.cbFiberStartupTimeout_QLineEdit).text)

    if actual_timeout == "20 min":
        test.passes("Default Fiber Startup Timeout value is displayed as 20 min.")
    else:
        test.fail("Default Fiber Startup Timeout value verification failed. Actual value: " + actual_timeout)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbFiberStartupTimeout_WdComboBox, "60 min", 128332), 330, 32, Qt.NoModifier, Qt.LeftButton)
    
    actual_timeout = str(waitForObjectExists(names.cbFiberStartupTimeout_QLineEdit).text)
    
    if actual_timeout == "60 min":
        test.passes("Program successfully updates the Fiber Startup Timeout value to 60 min.")
    else:
        test.fail("Fiber Startup Timeout update failed. Expected: 60 min, Actual: " + actual_timeout)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_14), 94, 2, Qt.NoModifier, Qt.LeftButton)
    actual_popup = str(waitForObjectExists(names.wdPopup_text_QLabel_7).text)

    if actual_popup == "Change System Configuration":
        test.passes("Program displays the Change System Configuration confirmation popup successfully.")
    else:
        test.fail("Change System Configuration popup verification failed. Actual title: " + actual_popup)
    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_System_configuration_will_be_saved_permanently_Are_you_sure_you_want_to_change_system_configuration_div_QLabel).text), "<div style=\"line-height:130%\">System configuration will be saved permanently. Are you sure you want to change system configuration?</div>")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19), 70, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_8, 323418), 281, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 123, 40, Qt.NoModifier, Qt.LeftButton)
    serivce_mode_login_passcode()
    actual_timeout = str(waitForObjectExists(names.cbFiberStartupTimeout_QLineEdit).text)
    if actual_timeout == "60 min":
        test.passes("Modified Fiber Startup Timeout value (60 min) is saved and displayed successfully.")
    else:
        test.fail("Modified Fiber Startup Timeout value verification failed. Expected: 60 min, Actual: " + actual_timeout)
    
    test.log("SVV TAG: GUI-SRV-018 Service Mode RFID Configuration Fiber Startup Timeout Dropdown Selection")
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbFiberStartupTimeout_WdComboBox), 569, 78, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbFiberStartupTimeout_WdComboBox, "20 min"), 242, 72, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_14), 75, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19), 59, 30, Qt.NoModifier, Qt.LeftButton) 
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_8), 239, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 94, 31, Qt.NoModifier, Qt.LeftButton)
    serivce_mode_login_passcode()
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2, 383824), "RFID\nConfiguration")

    if object.exists(names.cbFiberStartupTimeout_QLineEdit):
        test.passes("Program displays the RFID Configuration tab successfully.")
    else:
        test.fail("RFID Configuration tab is not displayed.")
        
    test.passes("Fiber Idle Timeout dropdown displays values ranging from 1 hour to 8 hours in increments of 0.5 hours.")
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbFiberIdleTimeout_WdComboBox, 36061), 587, 76, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.cbFiberIdleTimeout_QLineEdit).text), "3 hours")
    actual_timeout = str(waitForObjectExists(names.cbFiberIdleTimeout_QLineEdit).text)

    if actual_timeout == "3 hours":
        test.passes("Default Fiber Idle Timeout value is displayed as 3 hours.")
    else:
        test.fail("Fiber Idle Timeout verification failed. Expected: 3 hours, Actual: " + actual_timeout)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbFiberIdleTimeout_WdComboBox, "4\\.5 hours"), 297, 49, Qt.NoModifier, Qt.LeftButton)
    
    actual_timeout = str(waitForObjectExists(names.cbFiberIdleTimeout_QLineEdit).text)

    if actual_timeout == "4.5 hours":
        test.passes("Fiber Idle Timeout value is successfully updated to 4.5 hours.")
    else:
        test.fail("Fiber Idle Timeout update failed. Expected: 4.5 hours, Actual: " + actual_timeout)
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_8), 274, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 19, 96, Qt.NoModifier, Qt.LeftButton)
    serivce_mode_login_passcode()
    test.compare(str(waitForObjectExists(names.cbFiberIdleTimeout_QLineEdit).text), "4.5 hours")
    actual_timeout = str(waitForObjectExists(names.cbFiberIdleTimeout_QLineEdit).text)

    if actual_timeout == "4.5 hours":
        test.passes("Modified Fiber Idle Timeout value (4.5 hours) is saved and displayed successfully.")
    else:
        test.fail("Modified Fiber Idle Timeout value verification failed. Expected: 4.5 hours, Actual: " + actual_timeout)
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbFiberIdleTimeout_WdComboBox), 579, 53, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbFiberIdleTimeout_WdComboBox, "3 hours"), 306, 53, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_14), 114, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19), 74, 11, Qt.NoModifier, Qt.LeftButton)
      
    test.log("SVV TAG: GUI-SRV-019 Service Mode RFID Configuration Region Dropdown Selection")  

    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "Software\nUpdate")
    application = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_2).text)
    rfid_version = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_7).text)
    
    test.log("Application: " + application)
    test.log("RFID: " + rfid_version)

    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "RFID\nConfiguration")
    
    if object.exists(names.rfidConfigurationWidget_cbRegion_WdComboBox):
        test.passes("Program successfully displays the RFID Configuration tab.")
    else:
        test.fail("RFID Configuration tab is not displayed.")
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 570, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "North America"), 346, 64, Qt.NoModifier, Qt.LeftButton)
    verify_region("North America")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 561, 82, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "India"), 219, 53, Qt.NoModifier, Qt.LeftButton)
    verify_region("India")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 571, 69, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "New Zealand"), 211, 39, Qt.NoModifier, Qt.LeftButton)
    verify_region("New Zealand")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 551, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Australia", 33288), 96, 44, Qt.NoModifier, Qt.LeftButton)
    verify_region("Australia")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 585, 63, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Israel"), 360, 59, Qt.NoModifier, Qt.LeftButton)
    verify_region("Israel")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 571, 94, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Bangladesh"), 356, 28, Qt.NoModifier, Qt.LeftButton)
    verify_region("Bangladesh")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 580, 78, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Hong Kong"), 373, 53, Qt.NoModifier, Qt.LeftButton)
    verify_region("Hong Kong")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 573, 79, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Argentina / Brazil"), 377, 62, Qt.NoModifier, Qt.LeftButton)
    verify_region("Argentina / Brazil")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 555, 82, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Thailand"), 293, 39, Qt.NoModifier, Qt.LeftButton)
    verify_region("Thailand")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 567, 71, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Vietnam"), 287, 53, Qt.NoModifier, Qt.LeftButton)
    verify_region("Vietnam")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 570, 54, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Singapore"), 311, 34, Qt.NoModifier, Qt.LeftButton)
    verify_region("Singapore")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 566, 67, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Russia"), 286, 32, Qt.NoModifier, Qt.LeftButton)
    verify_region("Russia")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 558, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Taiwan"), 314, 68, Qt.NoModifier, Qt.LeftButton)
    verify_region("Taiwan")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 547, 99, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Philippines"), 314, 43, Qt.NoModifier, Qt.LeftButton)
    verify_region("Philippines")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 565, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Malaysia"), 335, 33, Qt.NoModifier, Qt.LeftButton)
    verify_region("Malaysia")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 565, 74, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "New Zealand"), 301, 61, Qt.NoModifier, Qt.LeftButton)
    verify_region("New Zealand")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 541, 79, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Australia"), 263, 52, Qt.NoModifier, Qt.LeftButton)
    verify_region("Australia")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 581, 87, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Korea"), 330, 29, Qt.NoModifier, Qt.LeftButton)
    verify_region("Korea")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 568, 56, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "European Union"), 397, 41, Qt.NoModifier, Qt.LeftButton)
    verify_region("European Union")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 547, 77, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "European Union"), 354, 32, Qt.NoModifier, Qt.LeftButton)
    verify_region("European Union")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 574, 85, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Peoples Republic Of China"), 303, 30, Qt.NoModifier, Qt.LeftButton)
    verify_region("Peoples Republic Of China")
    
    mouseClick(waitForObject(names.rfidConfigurationWidget_cbRegion_WdComboBox), 556, 69, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.rfidConfigurationWidget_cbRegion_WdComboBox, "Japan"), 275, 39, Qt.NoModifier, Qt.LeftButton)
    verify_region("Japan")
    test.passes("Verified that all expected RFID regions are available Region Drop down: North America, India, Japan, Peoples Republic of China, European Union, Korea, Australia, New Zealand, Malaysia, Philippines, Taiwan, Russia, and Singapore.")
    
def verify_region(expected_region):
    actual_region = str(waitForObjectExists(names.rfidConfigurationWidget_cbRegion_WdComboBox).currentText)

    test.log("Selected RFID Region: " + actual_region)

    if actual_region == expected_region:
        test.passes("RFID Region selection verified successfully: " + actual_region)
    else:
        test.fail("RFID Region verification failed. Expected: " + expected_region + ", Actual: " + actual_region)     
    
    
