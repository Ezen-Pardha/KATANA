# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

    waitForObjectExists(names.wdTitleBar_text_QLabel_22),
    waitForObjectExists(names.fiberInfoScreen_lbTitle_QLabel),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_6),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_2),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_5),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_3),
    waitForObjectExists(names.fiberInfoScreen_text_QLabel_4),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_29),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_30)
]
    
    expected_strings = [
    "Settings > Fiber Information",
    "Currently inserted fiber information:",
    "Fiber core diameter:",
    "microns",
    "Fiber parameter restriction:",
    "enabled",
    "Fiber uses remaining:",
    "Fiber serial number:",
    "Back",
    "Home"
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4), 112, 34, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
