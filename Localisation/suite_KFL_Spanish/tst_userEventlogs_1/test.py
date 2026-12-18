# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_6),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Conecte_memoria_USB_y_pulse_ACEPTAR_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_12),
        waitForObjectExists(names.wdPopup_lbText_QLabel_13)
    ]

    expected_strings = [
        "Export logs",
        "attach USB stick and hit OK.",
        "Ok",
        "Cancel"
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
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))

    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10))

    test.compare(
        " ".join(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Conecte_memoria_USB_y_pulse_ACEPTAR_div_QLabel).text).replace(
            '<div style="line-height:130%">', ''
        ).replace('</div>', '').split()),
        "Conecte memoria USB y pulse ACEPTAR."
    )

    verify_login_localization("Spanish")