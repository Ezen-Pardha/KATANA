# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_7),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_El_nombre_introducido_ya_existe_elija_otro_nombre_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]

    expected_strings = [
    "maximum number",
    "Maximum number of physicians for entire system. To create new presets others need to be deleted.",
    "OK"
]    
    validate_localization(
        objects,
        "Max physicians",
        expected_strings,
        language,
        EXCEL_PATH
    )



def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_1_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    mouseClick(waitForObject(names.keyboardPopup_keyboard_QWidget))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_2_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_3_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_4_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_5_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_6_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_7_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_8_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_8_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel))
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_3))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_3))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    clickButton(waitForObject(names.homeScreen_btMyPresets_WdToolButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_6))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_7))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_8))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_9))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_4))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3))
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_8))
    clickButton(waitForObject(names.wdScrollArea_item_0_WdPhysicianViewItem))
    verify_login_localization("Spanish")

    # mouseClick(waitForObject(names.wdPopup_lbText_QLabel_3))
    # mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_3))
    # mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    # clickButton(waitForObject(names.homeScreen_btMyPresets_WdToolButton))
    # mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon))
    # mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3))
    # mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_6))
    # mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_7))
    # mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_8))
    # mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_9))
    # clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_4))
    # mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3))
    # mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_8))
    # clickButton(waitForObject(names.wdScrollArea_item_0_WdPhysicianViewItem))
    test.fail("Maximum Number of Physicians For entire System is not In Excel")

    
    

   
