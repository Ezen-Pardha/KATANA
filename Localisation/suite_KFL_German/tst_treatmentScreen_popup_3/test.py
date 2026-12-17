# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_lbTitle_WdLabel_2),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Bitte_best_tigen_Sie_dass_Sie_den_Zielstrahl_deaktivieren_m_chten_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_18),
        waitForObjectExists(names.wdPopup_lbText_QLabel_19)
    ]

    expected_strings = [
        "Aiming Beam Verification",
        "Please Confirm that you would like to turn off the aiming beam",
        "Cancel",
        "OK"
    ]

    validate_localization(
        objects,
        "Amining Beam Verify",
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 230, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2), 120, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_4), 86, 47, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_7), 152, 38, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("German")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
    

    
