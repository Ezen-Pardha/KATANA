# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_7),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Export_fehlgeschlagen_Stellen_Sie_sicher_dass_der_USB_Speicherstick_am_System_angeschlossen_ist_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_16)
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
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 76, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 175, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 175, 48, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6), 62, 30, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("German")
