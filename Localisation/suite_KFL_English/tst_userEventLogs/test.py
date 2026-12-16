# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_7),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Export_Failed_Ensure_USB_is_inserted_into_the_system_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_15)
    ]

    expected_strings = [
        "Export to USB",
        "Export Failed. Ensure USB is inserted into the system.",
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
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 76, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 175, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12), 159, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6), 94, 41, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English")
