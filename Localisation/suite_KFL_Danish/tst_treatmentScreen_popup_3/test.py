# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_5),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Bekr_ft_at_du_gerne_vil_deaktivere_sigtestr_len_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_10),
        waitForObjectExists(names.wdPopup_lbText_QLabel_11)
    ]

    expected_strings = [
        "Aiming Beam verification",
        "Please Confirm that you would like to turn off the aiming beam",
        "OK",
        "Cancel"
    ]

    validate_localization(
        objects,
        "Aiming Beam Verify",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3))
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_4))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_5))

    verify_login_localization("Danish")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
    
