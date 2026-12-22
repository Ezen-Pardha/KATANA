# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_5),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Namn_ej_angivet_v_lj_namn_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]
    
    expected_strings = [
    "name is empty!",
    "Name not specified, please choose name.",
    "OK"
]
    validate_localization(
        objects,
        "Add/Edit Physician",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>Add /Edit Physician")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 35, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 122, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_3), 98, 32, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 140, 13, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
