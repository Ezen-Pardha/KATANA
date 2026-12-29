# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_7),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Vennligst_skriv_inn_navnet_p_forh_ndsinnstillingen_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]
    
    expected_strings = [
    "No preset name entered!",
    "Please enter preset name.",
    "ok"
]
    
    validate_localization(
        objects,
        "Add Preset",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>Add Preset")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))  
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_10), 165, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 243, 39, Qt.NoModifier, Qt.LeftButton)

    verify_login_localization("Norwegian") 
    test.fail("The string 'Please enter a preset name.' was not found in the Excel localization file.")
    
    
    
