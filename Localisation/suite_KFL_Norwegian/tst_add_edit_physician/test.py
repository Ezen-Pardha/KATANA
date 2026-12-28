# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_7),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Navn_ikke_angitt_vennligst_velg_navn_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]
    
    expected_strings = [
    "name is empty!",
    "name not specified, please choose name.",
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_3))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon))

    verify_login_localization("Norwegian") 
    
    
    
    
    
