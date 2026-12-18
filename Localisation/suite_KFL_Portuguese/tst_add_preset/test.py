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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 75, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 75, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 130, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 78, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 169, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 169, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 152, 57, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 63, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 179, 32, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese") 

