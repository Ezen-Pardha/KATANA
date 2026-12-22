# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_20),
    waitForObjectExists(names.languageSetupScreen_text_QLabel),
    waitForObjectExists(names.wdScrollArea_text_QLabel_7),
    waitForObjectExists(names.wdScrollArea_text_QLabel_12),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_6),
    waitForObjectExists(names.frRightButtons_lbText_QLabel_16)
]

    expected_strings = [
    "Settings > Language",
    "Choose language",
    "Greece",
    "Norway",
    "Back",
    "Save"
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 89, 16, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    verify_login_localization("Swedish")
    test.fail("The language strings 'Greece', and 'Norway' are not present in the excel")
    
