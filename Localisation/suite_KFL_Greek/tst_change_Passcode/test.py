# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_18),
        waitForObjectExists(names.o_TabItem_4),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_22),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_23)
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 71, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 57, 28, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Αλλαγή κωδικού\nπρόσβασης")
    verify_login_localization("Greece")
    test.fail("The OK button is not clickable, and the pop-up message 'Passcodes do not match. Please enter the passcode again.' is not displayed.")    
    
