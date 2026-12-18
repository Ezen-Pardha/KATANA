# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    #
    # test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_17).text), "> ... > Einrichtung des Systems")
    # test.compare(waitForObjectExists(names.zugangscode_ndern_TabItem).text, "Zugangscode\nändern")
    # test.compare(str(waitForObjectExists(names.changePasscodeWidget_text_QLabel).text), "1. Bitte geben Sie den neuen Zugangscode ein.")
    # test.compare(str(waitForObjectExists(names.changePasscodeWidget_text_QLabel_2).text), "2. Bitte bestätigen Sie den Zugangscode.")
    # test.compare(str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_20).text), "Zurück")
    # test.compare(str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_21).text), "Startseite")

        waitForObjectExists(names.wdTitleBar_text_QLabel_17),
        waitForObjectExists(names.zugangscode_ndern_TabItem),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 71, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 137, 23, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Zugangscode\nändern")
    verify_login_localization("German")
    test.fail("The OK button is not clickable, and the pop-up message 'Passcodes do not match. Please enter the passcode again.' is not displayed.")    
    
