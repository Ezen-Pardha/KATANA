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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 267, 65, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon), 70, 50, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese")
    test.fail("Standard pulsed (square-shaped) laser emission string is not found in excel")
