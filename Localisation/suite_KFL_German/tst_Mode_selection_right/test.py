# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdCentral_lbText_QLabel),
    waitForObjectExists(names.wdCentral_lbText_QLabel_2),
    waitForObjectExists(names.wdCentral_lbText_QLabel_3),
    waitForObjectExists(names.wdCentral_lbText_QLabel_6),
    waitForObjectExists(names.wdCentral_lbText_QLabel_5),
    waitForObjectExists(names.wdCentral_lbText_QLabel_4),
    waitForObjectExists(names.wdPopup_lbText_QLabel_8),
    waitForObjectExists(names.wdPopup_lbText_QLabel_9),
    waitForObjectExists(names.wdCentral_lbText_QLabel_7),
    waitForObjectExists(names.wdCentral_titleLabel_QLabel),
    waitForObjectExists(names.wdCentral_descriptionLabel_QLabel)

]
    
    expected_strings = [
    "MRP",
    "Fine Particle",
    "Large Particle",
    "Continuous Wave",
    "Tissue Cut",
    "Tissue Ablate",
    "Cancel",
    "OK",
    "Standard",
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
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_3))
    verify_login_localization("German")
    test.fail("'Standard pulsed (square-shaped) laser emission' string is not found in the excel")
