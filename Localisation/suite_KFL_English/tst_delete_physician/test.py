# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_5),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Do_you_want_to_delete_the_selected_physicians_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3),
    waitForObjectExists(names.wdPopup_lbText_QLabel_11)
]
    
    expected_strings = [
    "Delete Physicians?",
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
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 89, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 196, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 85, 34, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 113, 40, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_2), 51, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_12), 84, 1, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_11), 113, 16, Qt.NoModifier, Qt.LeftButton)
    
    
    
    
    
