# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [

    waitForObjectExists(names.wdPopup_text_QLabel),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Haluatko_varmasti_kirjautua_ulos_j_rjestelm_st_div_QLabel),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5), 130, 7, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish")
    test.fail("The string 'Are you sure you want to log off the system?' was not found in the Excel localization file.")

    
