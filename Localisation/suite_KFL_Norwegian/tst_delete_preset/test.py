# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_9),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Vil_du_slette_de_valgte_forh_ndsinnstillingene_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_16),
    waitForObjectExists(names.wdPopup_lbText_QLabel_17)
]
    
    expected_strings = [
    "Delete presets?",
    "Do you want to delete the selected presets?",
    "No",
    "Yes"
]
    
    validate_localization(
        objects,
        "Delete Preset",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>Add/Edit Preset>>Delete Preset")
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_6))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_10))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_5))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_14))
 
    verify_login_localization("Norwegian") 
    
