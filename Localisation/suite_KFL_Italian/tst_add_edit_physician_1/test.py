# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_7),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Il_nome_inserito_esiste_gi_scegliere_un_altro_nome_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]
    
    expected_strings = [
    "name already exists!",
    "The entered name already exists, please choose another name.",
    "ok"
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_3))

    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_D_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_f_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_u_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_l_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon))

    verify_login_localization("Italian") 
    
    
    
    
    
