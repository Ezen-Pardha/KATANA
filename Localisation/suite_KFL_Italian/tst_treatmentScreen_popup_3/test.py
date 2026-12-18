# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_lbTitle_WdLabel_2),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Confermare_che_si_desidera_disattivare_il_faro_di_puntamento_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_11),
        waitForObjectExists(names.wdPopup_lbText_QLabel_10)
    ]
    
    expected_strings = [
        "Aiming Beam verification",
        "Please Confirm that you would like to turn off the aiming beam",
        "ok",
        "Cancel"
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3))
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_4), 182, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_22), 92, 2, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Italian")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
    

    
