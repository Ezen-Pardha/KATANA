# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_4),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_The_name_of_the_preset_already_exists_please_choose_another_name_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]
    
    expected_strings = [
    "Preset name exists!",
    "The name of the preset already exists, please choose another name.",
    "OK"
]
    
    validate_localization(
        objects,
        "Preset Exists",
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 156, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 90, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 26, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 41, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 145, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 140, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 88, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 55, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5, 79068), 266, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 266, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 175, 42, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_H_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_d_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_D_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_u_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_g_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 70, 40, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6), 131, 10, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Norwegian")
    test.fail("The string 'The name of the preset already exists, please choose another name.' was not found in Excel")
    
