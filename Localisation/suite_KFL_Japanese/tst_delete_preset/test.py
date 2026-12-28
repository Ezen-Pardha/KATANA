# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
 
    waitForObjectExists(names.wdPopup_text_QLabel_9),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_div_QLabel_8),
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
        "Deleet Preset",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>Add/Edit Preset>>Delete Preset")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 115, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_6))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 100, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 237, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 237, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 237, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_3), 131, 28, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_pbPresetName_QLabel), 184, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 138, 38, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.keyboardPopup_wdEdit_WdLineEdit), "test1")
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 130, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdToolBar_frRightButtons_QFrame_6), 269, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 250, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_8), 179, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_9), 78, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_16))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_11))

    verify_login_localization("Japanese") 
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10), 51, 32, Qt.NoModifier, Qt.LeftButton)
  
    
