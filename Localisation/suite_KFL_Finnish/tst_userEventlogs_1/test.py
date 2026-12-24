# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_lbTitle_WdLabel),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Aseta_USB_muistitikku_ja_valitse_OK_div_QLabel),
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 115, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 77, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 128, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 76, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 175, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_9), 145, 25, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Finnish")
    
