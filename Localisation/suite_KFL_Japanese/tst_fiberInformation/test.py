# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_20),
    waitForObjectExists(names.fiberInfoScreen_lbTitle_QLabel),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_2),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_2),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_3),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_4),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_5),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_29),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_30)
]
    
    expected_strings = [
    "Settings > Fiber information",
    "currently inserted fiber:",
    "Fiber core diameter:",
    "Fiber parameter restriction:",
    "enabled",
    "fiber uses remaining:",
    "Fiber serial number:",
    "Home",
    "Back"
]
    
    validate_localization(
        objects,
        "Fiber Information",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>> FiberInformation")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 115, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4))

    verify_login_localization("Japanese")
    test.fail("The 'Information about the currently inserted fiber' string was not found in Excel. Also, the expected value 'Enabled' differs from the Excel translation, and the UI displays a different value.") 
