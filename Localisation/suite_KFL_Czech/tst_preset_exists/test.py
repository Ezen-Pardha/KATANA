# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_5),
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
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 145, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 140, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_15), 259, 43, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 108, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 197, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 197, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 198, 63, Qt.NoModifier, Qt.LeftButton)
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
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 78, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 244, 43, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
    test.fail("The string 'The name of the preset already exists, please choose another name.' was not found in Excel")
    
    
    
