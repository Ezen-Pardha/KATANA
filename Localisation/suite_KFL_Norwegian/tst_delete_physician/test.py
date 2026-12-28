# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_7),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Vil_du_slette_de_valgte_legene_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3),
    waitForObjectExists(names.wdPopup_lbText_QLabel_18)
]
    
    expected_strings = [
    "Delete physicians?",
    "Do you want to delete the selected physicians?",
    "No",
    "Yes"
]
    validate_localization(
        objects,
        "Delete Physician",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>Delete Physician")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_3))
    
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12))

    verify_login_localization("Norwegian")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6)) 
    
    
