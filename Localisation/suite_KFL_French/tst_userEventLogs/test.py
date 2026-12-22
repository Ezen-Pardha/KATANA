# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_6),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_chec_d_exportation_S_assurer_que_la_cl_USB_est_connect_e_au_syst_me_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_13)
    ]

    expected_strings = [
        "Export to USB",
        "Export failed. Ensure USB is inserted into the system.",
        "OK"
    ]

    validate_localization(
        objects,
        "Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))

    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_12))

   
    verify_login_localization("French")
    
