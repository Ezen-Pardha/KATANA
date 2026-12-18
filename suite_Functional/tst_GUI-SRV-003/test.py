# -*- coding: utf-8 -*-

import names
from common import *

def main():
    
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel), 128, 0, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 113, 25, Qt.NoModifier, Qt.LeftButton)
    if str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text) == "Settings":
        test.passes("Settings screen is displayed successfully.")
    else:
        test.fail("Settings screen is not displayed.")
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 119, 18, Qt.NoModifier, Qt.LeftButton)
    if waitForObjectExists(names.gbPasscode_inputFrame_PasscodeInputWidget).visible:
        test.passes("Numeric Keypad is displayed successfully.")
    else:
        test.fail("Numeric Keypad is not visible.")
    serivce_mode_login_passcode()
    
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_3).text)

    if actual_title == "Service":
        test.passes("Confirmed that the program enters Service Mode successfully.")
    else:
        test.fail("Program failed to enter Service Mode. Actual title: " + actual_title)
    
    fiber_status = str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).text)

    if fiber_status == "N/A":
        test.passes("Fiber limitation is in Unlimited.")
    else:
        test.fail("Fiber limitation is not unlimited: " + fiber_status)
   
    actual_text = str(waitForObjectExists(names.systemConfigurationWidget_lbText_QLabel_3).text)
    
    if actual_text == "150µm Fiber\nLimited":
        test.passes("Confirmed that 150µm Fiber Limited status is displayed correctly.")
    else:
        test.fail("150µm Fiber Limited status verification failed. Actual text: " + actual_text)
    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_3), 111, 32, Qt.NoModifier, Qt.LeftButton)
    test.passes("Clicked the 150 µm Fiber Limitation button.")
    actual_text = str(waitForObjectExists(names.wdPopup_text_QLabel_2).text)

    if actual_text == "Change Critical System Configuration":
        test.passes("Confirmed that the Change Critical System Configuration popup appears after clicking the 150 µm Fiber Limitation button.")
    else:
        test.fail("Change Critical System Configuration popup was not displayed. Actual text: " + actual_text)
    
    
    actual_text = str(waitForObjectExists(names.wdPopup_lbText_QLabel_6).text)

    if actual_text == "Yes":
        test.passes("Yes confirmation option is displayed in the popup.")
    else:
        test.fail("Yes confirmation option is not displayed. Actual text: " + actual_text)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_6), 197, 18, Qt.NoModifier, Qt.LeftButton)
    test.passes("Clicked on Yes button")
  
    actual_text = str(waitForObjectExists(names.wdPopup_text_QLabel_7).text)

    if actual_text == "Unlimited Fiber Activation Date":
        test.passes("Unlimited Fiber Activation Date field is displayed correctly.")
    else:
        test.fail("Unlimited Fiber Activation Date field verification failed. Actual text: " + actual_text)
  
    actual_text = str(waitForObjectExists(names.wdCentral_text_QLabel).text)

    if actual_text == "Unlimited fibers available as of this date:":
        test.passes("Unlimited fibers activation date instruction is displayed correctly.")
    else:
        test.fail("Unlimited fibers activation date instruction verification failed. Actual text: " + actual_text)
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    doubleClick(waitForObject(names.wdCentral_btDecrease_WdPushButton_3), 62, 49, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.wdCentral_btDecrease_WdPushButton_3), 62, 49, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton_3))
    clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton_3))
    clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton_3))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_16), 152, 40, Qt.NoModifier, Qt.LeftButton)
   
    actual_text = str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).text)

    if actual_text == "Fiber\nMFG date":
        test.passes("Fiber MFG date label is displayed correctly.")
    else:
        test.fail("Fiber MFG date label verification failed. Actual text: " + actual_text)
    actual_value = str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_8).text)

    if actual_value == "05/05/2028":
        test.passes("Fiber MFG date is displayed correctly as 05/05/2028.")
    else:
        test.fail("Fiber MFG date verification failed. Expected: 05/05/2028, Actual: " + actual_value)
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_lbText_QLabel_3).text), "150µm Fiber\nUnlimited")  
    fiber_label = str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).text)
    fiber_date = str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_8).text)
    if fiber_label == "Fiber\nMFG date" and fiber_date == "05/05/2028":
        test.passes("Unlimited fiber status and Fiber MFG date are displayed correctly.")
    else:
        test.fail("Unlimited fiber details verification failed. Label: " + fiber_label + ", Date: " + fiber_date)

    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_3), 31, 45, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_6), 3, 7, Qt.NoModifier, Qt.LeftButton)
        
   

    
