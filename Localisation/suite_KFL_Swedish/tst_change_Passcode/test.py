# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_18),
        waitForObjectExists(names.o_ndra_l_senord_TabItem),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_23),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_24)
    ]

    expected_strings = [
        "Settings > System Setup",
        "Change Passcode",
        "1. Please enter new Passcode",
        "2. Please confirm the Passcode",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Change passcode",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Settings>>System Setup >> Change Passcode")

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 71, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 190, 26, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Ändra\nlösenord")
    verify_login_localization("Swedish")
    test.fail("The OK button is not clickable, and the pop-up message 'Passcodes do not match. Please enter the passcode again.' is not displayed.")    
    
