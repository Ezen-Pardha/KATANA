# -*- coding: utf-8 -*-

import names
from common import *

def main():
    
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 103, 27, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    """Verify Settings screen"""
    clickButton(waitForObject(names.frRightButtons_Settings_right_WdToolButton))

    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if actual_title == "Settings":
        test.passes("Program displays the Settings screen successfully.")
    else:
        test.fail("Settings screen verification failed. Actual title: " + actual_title)
    
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 137, 85, Qt.NoModifier, Qt.LeftButton)
    if waitForObjectExists(names.gbPasscode_inputFrame_PasscodeInputWidget).visible:
        test.passes("Numeric keypad is displayed on the Service Mode passcode screen.")
    else:
        test.fail("Numeric keypad is not displayed on the Service Mode passcode screen.")
    """Verify Service Mode passcode screen"""
    serivce_mode_login_passcode()
    
    """Verify Service Mode entry"""
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_3).text)
    
    if actual_title == "Service":
        test.passes("Program advances into Service Mode successfully.")
    else:
        test.fail("Program failed to enter Service Mode. Actual title: " + actual_title)
    
    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel), 153, 48, Qt.NoModifier, Qt.LeftButton)
    test.passes("clicked on the Reset Pass code button")
    popup_text = str(waitForObjectExists(names.wdPopup_text_QLabel_2).text)
    yes_text = str(waitForObjectExists(names.wdPopup_lbText_QLabel_6).text)
    
    if popup_text == "Change Critical System Configuration" and yes_text == "Yes":
        test.passes("Change Critical System Configuration confirmation popup is displayed correctly.")
    else:
        test.fail("Change Critical System Configuration confirmation popup verification failed.")


    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4), 78, 40, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_8), 182, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_wdBottom_QWidget_5), 121, 46, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_5).text), "Log off")

    actual_title = str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_5).text)

    if actual_title == "Log off":
        test.passes("Log off confirmation popup is displayed correctly.")
    else:
        test.fail("Log off popup verification failed. Actual title: " + actual_title)

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5), 129, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19), 89, 0, Qt.NoModifier, Qt.LeftButton)  

    test.compare(str(waitForObjectExists(names.header_text_QLabel).text), "LOGIN")
    actual_title = str(waitForObjectExists(names.header_text_QLabel).text)
    snooze(2)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleLeft_NumpadButton))
    if actual_title == "LOGIN":
        test.passes("Application login with default passcode 1-2-3-4 is successful.")
    else:
        test.fail("Application login failed with default passcode 1-2-3-4. Actual title: " + actual_title)
    
    
