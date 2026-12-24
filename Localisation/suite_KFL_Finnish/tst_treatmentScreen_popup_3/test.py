# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_9),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Vahvista_ett_haluat_sammuttaa_t_ht_yss_teen_div_QLabel),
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 309, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2), 112, 44, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6), 104, 37, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
    

    
