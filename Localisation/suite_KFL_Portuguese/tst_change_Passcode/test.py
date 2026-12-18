# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_18),
        waitForObjectExists(names.altere_a_senha_de_acesso_TabItem),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 71, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 165, 37, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Altere a\nsenha \n\nde acesso")
    verify_login_localization("Portuguese")
    test.fail("The OK button is not clickable, and the pop-up message 'Passcodes do not match. Please enter the passcode again.' is not displayed.")    
    
