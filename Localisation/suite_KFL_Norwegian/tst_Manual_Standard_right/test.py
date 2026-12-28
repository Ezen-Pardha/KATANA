# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_3),
        waitForObjectExists(names.wdCentral_lbText_QLabel),
        waitForObjectExists(names.wdCentral_lbText_QLabel_2),
        waitForObjectExists(names.wdCentral_lbText_QLabel_3),
        waitForObjectExists(names.wdCentral_lbText_QLabel_4),
        waitForObjectExists(names.wdCentral_lbText_QLabel_5),
        waitForObjectExists(names.wdCentral_lbText_QLabel_6),
        waitForObjectExists(names.wdCentral_lbText_QLabel_7),
        waitForObjectExists(names.wdCentral_titleLabel_QLabel),
        waitForObjectExists(names.wdCentral_descriptionLabel_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_7),
        waitForObjectExists(names.wdPopup_lbText_QLabel_8)
    ]

    expected_strings = [
        "Right: Select Mode",
        "Standard",
        "MRP",
        "Fine Particle",
        "Large Particle",
        "Continuous Wave",
        "Tissue Cut",
        "Tissue Ablate",
        "Standard",
        "Standard pulsed (square-shaped) laser emission",
        "Cancel",
        "OK"
    ]

    validate_localization(
        objects,
        "Manual Standard",
        expected_strings,
        language,
        EXCEL_PATH
    )

def main():
    test.log("Home>>Manual>>Standard")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 156, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 90, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 26, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 41, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 332, 97, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.pulseModeWidget_wdBottom_QWidget), 129, 64, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Norwegian")
    test.fail("Standard pulsed (square-shaped) laser emission string is not found in excel")
