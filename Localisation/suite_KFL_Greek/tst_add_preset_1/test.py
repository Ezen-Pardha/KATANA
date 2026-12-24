# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [

    waitForObjectExists(names.wdPopup_text_QLabel_5),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_div_QLabel_8),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]
    
    expected_strings = [
    "No Preset name entered!",
    "Please enter Preset name.",
    "OK"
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 64, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 125, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 230, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 77, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_10), 288, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_10), 288, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 237, 32, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 86, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 80, 35, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece") 
    test.fail("The string 'Please enter preset name.' was not found in the Excel localization file.")  
