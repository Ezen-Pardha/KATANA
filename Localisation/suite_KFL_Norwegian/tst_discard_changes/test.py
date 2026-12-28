# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.genericPopup_lbTitle_WdLabel),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Vil_du_forkaste_endringene_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3),
    waitForObjectExists(names.wdPopup_lbText_QLabel_18)
]
    
    expected_strings = [
    "Discard changes?",
    "Do you want to discard the changes?",
    "No",
    "Yes"
]
    
    validate_localization(
        objects,
        "Discard Changes",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>Add Preset>> HomeButtom")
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

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5))
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_12))


    verify_login_localization("Norwegian")
    
