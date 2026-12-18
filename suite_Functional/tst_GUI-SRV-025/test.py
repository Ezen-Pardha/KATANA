# -*- coding: utf-8 -*-

import names
from common import *

def main():
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel), 80, 2, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    clickButton(waitForObject(names.frRightButtons_Settings_right_WdToolButton))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 198, 24, Qt.NoModifier, Qt.LeftButton)
    serivce_mode_login_passcode()
    # 1. Verify Service Mode
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_3).text)
    
    if actual_title == "Service":
        test.passes("Program successfully enters Service Mode.")
    else:
        test.fail("Service Mode entry verification failed. Actual title: " + actual_title)
    
    # 2. Verify failed system tests are marked

    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "System\nChecks")
    clickButton(waitForObject(names.stackedWidget_btSystemTest_WdToolButton))

    snooze(60)

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_14), 89, 19, Qt.NoModifier, Qt.LeftButton)
    
    
    failed_test_indicators = [
        names.systemChecksWidget_lbRight_QLabel_2,
        names.systemChecksWidget_lbRight_QLabel_3,
        names.systemChecksWidget_lbRight_QLabel_4,
        names.systemChecksWidget_lbRight_QLabel_5,
        names.systemChecksWidget_lbRight_QLabel_6,
        names.systemChecksWidget_lbRight_QLabel_7,
        names.systemChecksWidget_lbRight_QLabel_8,
        names.systemChecksWidget_lbRight_QLabel_9,
        names.systemChecksWidget_lbRight_QLabel_10,
        names.systemChecksWidget_lbRight_QLabel_11,
        names.systemChecksWidget_lbRight_QLabel_12,
        names.systemChecksWidget_lbRight_QLabel_13
    ]
    
    all_indicators_visible = True
    
    for indicator in failed_test_indicators:
        if not object.exists(indicator):
            all_indicators_visible = False
            break
    
    if all_indicators_visible:
        test.passes("System test results are displayed successfully, including indicators for failed tests.")
    else:
        test.fail("One or more system test result indicators are missing.")
        
