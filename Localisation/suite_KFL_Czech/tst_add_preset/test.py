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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 75, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 75, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 130, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 119, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 274, 45, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 274, 45, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 213, 57, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 25, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 110, 37, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech") 

