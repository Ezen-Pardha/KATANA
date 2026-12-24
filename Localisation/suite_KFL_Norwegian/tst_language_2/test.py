# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdScrollArea_text_QLabel_10),
    waitForObjectExists(names.wdScrollArea_text_QLabel_12),
    waitForObjectExists(names.wdScrollArea_text_QLabel_7),
    waitForObjectExists(names.wdScrollArea_text_QLabel_13),
    waitForObjectExists(names.wdScrollArea_text_QLabel_11),
    waitForObjectExists(names.wdScrollArea_text_QLabel_14),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_6),
    waitForObjectExists(names.languageSetupScreen_text_QLabel)
]

    expected_strings = [
    "Swedish",
    "Japanese",
    "Czech",
    "Denmark",
    "Finland",
    "The Netherlands",
    "Back",
    "Choose language"
]

    validate_localization(
        objects,
        "Languauge",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Settings >>Language")

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))

    verify_login_localization("Norwegian")
    test.fail("The language strings 'Czech', 'Denmark', 'Finland', and 'The Netherlands' on the Language page were not localized.")
    