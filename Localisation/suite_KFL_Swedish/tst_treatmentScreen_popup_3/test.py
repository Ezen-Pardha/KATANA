# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_8),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Bekr_fta_att_du_vill_st_nga_av_riktstr_len_div_QLabel),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 309, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2), 94, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_18), 123, 12, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
