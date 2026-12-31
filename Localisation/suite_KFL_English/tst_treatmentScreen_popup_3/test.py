# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdPopup_text_QLabel_8),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Please_confirm_that_you_would_like_to_turn_off_the_aiming_beam_div_QLabel),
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 309, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2), 85, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_4), 51, 60, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_17), 123, 8, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
    

    
