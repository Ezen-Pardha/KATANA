# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel), 
    waitForObjectExists(names.wdCentral_div_style_line_height_130_r_du_s_ker_p_att_du_vill_logga_ut_fr_n_systemet_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_10),
    waitForObjectExists(names.wdPopup_lbText_QLabel_4),
]

    expected_strings = [
    "Log off",
    "Are you sure you want to log off the system?",
    "No",
    "Yes"
]

    validate_localization(
        objects,
        "Logoff",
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
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5), 130, 7, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("The string 'Are you sure you want to log off the system?' was not found in the Excel localization file.")

    
