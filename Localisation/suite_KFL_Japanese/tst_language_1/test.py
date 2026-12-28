# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_18),
    waitForObjectExists(names.languageSetupScreen_text_QLabel),
    waitForObjectExists(names.wdScrollArea_text_QLabel_10),
    waitForObjectExists(names.wdScrollArea_text_QLabel_7),
    waitForObjectExists(names.wdScrollArea_text_QLabel_11),
    waitForObjectExists(names.wdScrollArea_text_QLabel_12),
    waitForObjectExists(names.wdScrollArea_text_QLabel_13),
    waitForObjectExists(names.wdScrollArea_text_QLabel_14),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_6)
]

    expected_strings = [
    "Settings > Language",
    "Choose language",
    "English",
    "Spanish",
    "French",
    "German",
    "Italian",
    "Portuguese",
    "Back"
]

    validate_localization(
        objects,
        "Languauge",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Settings >> Language")

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 115, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 70, 8, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 197, 90, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 114, 17, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btUpArrow_WdPushButton_2))
    clickButton(waitForObject(names.frLeftButtons_Back_left_WdToolButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 194, 57, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Japanese")
    










