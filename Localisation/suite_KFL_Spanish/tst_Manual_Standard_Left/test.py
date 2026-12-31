# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
        
    waitForObjectExists(names.wdPopup_text_QLabel_4),
    waitForObjectExists(names.wdCentral_lbText_QLabel),
    waitForObjectExists(names.wdCentral_titleLabel_QLabel),
    waitForObjectExists(names.wdCentral_descriptionLabel_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_8),
    waitForObjectExists(names.wdPopup_lbText_QLabel_9),
    waitForObjectExists(names.wdCentral_lbText_QLabel_2),
    waitForObjectExists(names.wdCentral_lbText_QLabel_3),
    waitForObjectExists(names.wdCentral_lbText_QLabel_4),
    waitForObjectExists(names.wdCentral_lbText_QLabel_5),
    waitForObjectExists(names.wdCentral_lbText_QLabel_6),
    waitForObjectExists(names.wdCentral_lbText_QLabel_7)
    
]
    expected_strings = [
    "Left: Select mode",
    "Standard",
    "Ok",
    "MRP",
    "Cancel",
    "Fine particle",
    "Large particle",
    "Tissue ablate",
    "Tissue cut",
    "Continuous wave",
    "Standard",
    "Standard pulsed (square-shaped) laser emission",
]
    validate_localization(
        objects,
        "Manual",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    test.log("Home>>Manual>>Standard")
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5))
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    verify_login_localization("Spanish")
    test.fail("Standard pulsed (square-shaped) laser emission string is not found in excel")
