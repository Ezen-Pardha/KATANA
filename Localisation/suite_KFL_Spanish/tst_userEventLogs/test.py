# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_6),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Error_al_exportar_Confirme_que_el_USB_est_insertado_en_el_sistema_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_13)
    ]

    expected_strings = [
        "Export to USB",
        "Export failed. Ensure USB is inserted into the system.",
        "ok"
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
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_12))

    test.compare(
        " ".join(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Error_al_exportar_Confirme_que_el_USB_est_insertado_en_el_sistema_div_QLabel).text).replace(
            '<div style="line-height:130%">', ''
        ).replace('</div>', '').split()),
        "Error al exportar. Confirme que el USB esté insertado en el sistema."
    )


    verify_login_localization("Spanish")