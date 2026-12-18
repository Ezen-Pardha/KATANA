# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_8),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Insira_o_dispositivo_de_mem_ria_USB_e_clique_OK_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_16),
        waitForObjectExists(names.wdPopup_lbText_QLabel_17)
    ]

    expected_strings = [
        "Export Logs",
        "Attach USB stick and hit OK.",
        "Cancel",
        "OK"
    ]

    validate_localization(
        objects,
        "Settings",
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
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 76, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 175, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_15), 199, 13, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Portuguese")
    
