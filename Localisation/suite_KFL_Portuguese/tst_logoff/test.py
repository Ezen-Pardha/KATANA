# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Tem_a_certeza_de_que_pretende_terminar_sess_o_no_sistema_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_10),
    waitForObjectExists(names.wdPopup_lbText_QLabel_4),
]

    expected_strings = [
    "Log off",
    "Are you sure you want to log off the system?",
    "No",
    "Yes"
]

    validate_localization(
        objects,
        "Logoff",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 52, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 65, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 118, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 97, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5), 130, 7, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese")
    test.fail("The string 'Are you sure you want to log off the system?' was not found in the Excel localization file.")
