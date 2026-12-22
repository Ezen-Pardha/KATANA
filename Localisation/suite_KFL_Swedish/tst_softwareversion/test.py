# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_21),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_2),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_3),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_4),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_5),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_6),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_7),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_8),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_9),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_10),
    waitForObjectExists(names.softwareVersionScreen_text_QLabel_11),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_27),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_28)
]
    
    expected_strings = [
    "Settings > Software Version",
    "System Serial Number:",
    "Software Version:",
    "Controller MCU:",
    "Controller FPGA:",
    "Laser Module MCU:",
    "Laser Module FPGA:",
    "Factory Procedures:",
    "Safety Board MCU:",
    "Safety Board FPGA:",
    "Optical Board MCU:",
    "Optical Board FPGA:",
    "Back",
    "Home"
]
    
    validate_localization(
        objects,
        "Software Version",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>> Software version")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 83, 2, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_2), 215, 85, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish") 
    test.fail("The System Serial Number string is not found in excel")
