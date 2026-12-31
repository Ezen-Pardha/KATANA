# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_4),
    waitForObjectExists(names.wdCentral_titleLabel_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_8),
    waitForObjectExists(names.wdPopup_lbText_QLabel_9),
    waitForObjectExists(names.wdCentral_lbText_QLabel),
    waitForObjectExists(names.wdCentral_lbText_QLabel_2),
    waitForObjectExists(names.wdCentral_lbText_QLabel_3),
    waitForObjectExists(names.wdCentral_lbText_QLabel_4),
    waitForObjectExists(names.wdCentral_lbText_QLabel_5),
    waitForObjectExists(names.wdCentral_titleLabel_QLabel),
    waitForObjectExists(names.wdCentral_descriptionLabel_QLabel),
    waitForObjectExists(names.wdCentral_lbText_QLabel_6)
]
    
    expected_strings = [
    "Left: Select Mode",
    "Standard",
    "Cancel",
    "OK",
    "MRP",
    "Fine Particle",
    "Large Particle",
    "Tissue Ablate",
    "Tissue Cut",
    "Continuous Wave",
    "Standard",
    "Standard pulsed (square-shaped) laser emission"
]    
    validate_localization(
        objects,
        "Mode Selection Left",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3))
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel))
    verify_login_localization("German")
    test.fail("'Standard pulsed (square-shaped) laser emission' string is not found in the excel")
