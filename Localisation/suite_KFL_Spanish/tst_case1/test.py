# -*- coding: utf-8 -*-

import names
from common import *


def create_20_presets():

    number_buttons = {
        "0": names.keyboardPopup_0_KeyButton,
        "1": names.keyboardPopup_1_KeyButton,
        "2": names.keyboardPopup_2_KeyButton,
        "3": names.keyboardPopup_3_KeyButton,
        "4": names.keyboardPopup_4_KeyButton,
        "5": names.keyboardPopup_5_KeyButton,
        "6": names.keyboardPopup_6_KeyButton,
        "7": names.keyboardPopup_7_KeyButton,
        "8": names.keyboardPopup_8_KeyButton,
        "9": names.keyboardPopup_9_KeyButton
    }

    for number in range(1, 21):

        for i in range(11):
            clickButton(waitForObject(names.keyboardPopup_btBackspace_WdPushButton))

        clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
        clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
        clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
        clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
        clickButton(waitForObject(names.keyboardPopup_t_KeyButton))


        clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))

        for digit in str(number):
            clickButton(waitForObject(number_buttons[digit]))

        clickButton(waitForObject(names.keyboardPopup_btOk_WdToolButton))

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_7),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_N_mero_m_ximo_de_preajustes_Para_crear_nuevos_preajustes_es_necesario_eliminar_otros_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_3)
]

    expected_strings = [
    "Maximum number",
    "Maximum number of presets. To create new presets others need to be deleted.",
    "ok"
]
    
    validate_localization(
        objects,
        "Max presets",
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

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel))
    create_20_presets()
    verify_login_localization("spanish")
    test.breakpoint()

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_2), 141, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_13), 338, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_21), 42, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_3), 132, 23, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.homeScreen_btMyPresets_WdToolButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 257, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_7), 69, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_16), 73, 37, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_wdPresetViewItem_1_WdPresetViewItem))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_17), 95, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_4), 44, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_18), 139, 42, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_2), 25, 15, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_3))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_7), 251, 88, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_5), 13, 55, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_8), 321, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_4), 26, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_18), 253, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_gridHolder_QWidget), 476, 291, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_19), 10, 0, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_16), 192, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_5), 10, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_17), 157, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_20), 33, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_18), 228, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_19), 51, 0, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_16), 240, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_21), 54, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_11), 94, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_17), 58, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_14), 79, 33, Qt.NoModifier, Qt.LeftButton)



   
