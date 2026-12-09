# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.cambiar_clave_de_acceso_TabItem),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel),
        waitForObjectExists(names.changePasscodeWidget_text_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_22),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_23)
    ]

    expected_strings = [
        "Change passcode",
        "1. please enter new passcode",
        "2. please Confirm the passcode",
        "Home",
        "Back"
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
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2))

    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget), "Cambiar clave de \nacceso")
    test.compare(" ".join(str(waitForObjectExists(names.cambiar_clave_de_acceso_TabItem).text).split()),
        "Cambiar clave de acceso"
    )

    verify_login_localization("Spanish")
    test.fail("The OK button is not clickable, and the pop-up message 'Passcodes do not match. Please enter the passcode again.' is not displayed.")    
    
