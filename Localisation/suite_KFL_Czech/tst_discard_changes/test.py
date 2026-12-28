# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_5),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Chcete_zahodit_zm_ny_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3),
    waitForObjectExists(names.wdPopup_lbText_QLabel_11)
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 65, 40, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 170, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 142, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 132, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 343, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 343, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 264, 75, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 106, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_11), 130, 39, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
    
    
    
