# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_5),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Haluatko_hyl_t_muutokset_div_QLabel),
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 65, 40, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 170, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 202, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 98, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 200, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 200, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 260, 50, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 120, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_17), 51, 4, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish")
