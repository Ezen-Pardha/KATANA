# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_5),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Zadan_jm_no_ji_existuje_zvolte_pros_m_jin_jm_no_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]
    
    expected_strings = [
    "Name already exists!",
    "The entered name already exists, please choose another name.",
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 35, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 122, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_3), 98, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_D_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_f_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_u_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_l_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 106, 5, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")    
