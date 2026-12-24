# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_4),
        waitForObjectExists(names.wdCentral_lbText_QLabel),
        waitForObjectExists(names.wdCentral_lbText_QLabel_2),
        waitForObjectExists(names.wdCentral_lbText_QLabel_3),
        waitForObjectExists(names.wdCentral_lbText_QLabel_4),
        waitForObjectExists(names.wdCentral_lbText_QLabel_5),
        waitForObjectExists(names.wdCentral_lbText_QLabel_6),
        waitForObjectExists(names.wdCentral_lbText_QLabel_7),
        waitForObjectExists(names.wdCentral_titleLabel_QLabel),
        waitForObjectExists(names.wdCentral_descriptionLabel_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_8),
        waitForObjectExists(names.wdPopup_lbText_QLabel_9)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 267, 65, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon), 102, 63, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish")
    test.fail("Standard pulsed (square-shaped) laser emission string is not found in excel")
