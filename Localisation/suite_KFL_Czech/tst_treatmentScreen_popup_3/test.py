# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_9),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Potvr_te_e_si_p_ejete_vypnout_zam_ovac_paprsek_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_19),
        waitForObjectExists(names.wdPopup_lbText_QLabel_20)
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 309, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_3), 119, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_18), 85, 0, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
    

    
