# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_7),
    waitForObjectExists(names.wdCentral_lbText_QLabel_8),
    waitForObjectExists(names.wdCentral_lbText_QLabel_9),
    waitForObjectExists(names.wdCentral_lbText_QLabel_10),
    waitForObjectExists(names.wdCentral_lbText_QLabel_11),
    waitForObjectExists(names.wdPopup_lbText_QLabel_14),
    waitForObjectExists(names.wdPopup_lbText_QLabel_15)
]
    
    expected_strings = [
    "Select Treatment Type",
    "Lithotripsy",
    "Soft Tissue",
    "BPH",
    "Other",
    "Cancel",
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 75, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 75, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 130, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_3), 132, 47, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_4), 343, 47, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_4), 343, 47, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 282, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 83, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 194, 32, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish") 

