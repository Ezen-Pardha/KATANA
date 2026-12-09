# -*- coding: utf-8 -*-
import re
import names
from common import *


def normalize_text(text):
    """Remove HTML tags and unnecessary whitespace."""
    text = re.sub(r"<[^>]+>", "", str(text))
    return " ".join(text.split())


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_3),
        waitForObjectExists(
            names.wdCentral_div_style_line_height_130_Se_restablecer_n_los_valores_predeterminados_del_haz_de_orientaci_n_Desea_continuar_div_QLabel
        ),
        waitForObjectExists(names.wdPopup_lbText_QLabel_6),
        waitForObjectExists(names.wdPopup_lbText_QLabel_7)
    ]

    expected_strings = [
        "Restore to Defaults?",
        "Aiming Beam Defaults will be restored. Do you wish to continue?",
        "Yes",
        "No"
    ]

    validate_localization(
        objects,
        "Aiming Beam Defaults",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log(
        "Home >> Preset Screen >> Default >> My Preferences >> "
        "Aiming Beam Defaults >> Restore Defaults Popup"
    )

    select_wired_footswitch()
    settings_to_languages()

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))

    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), 
             "Haz de orientación \npredeterminado")

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8))

    test.compare(
        normalize_text(waitForObjectExists(names.wdPopup_text_QLabel_3).text),
        "¿Restaurar a valores predeterminados?"
    )
    test.compare(
        normalize_text(
            waitForObjectExists(
                names.wdCentral_div_style_line_height_130_Se_restablecer_n_los_valores_predeterminados_del_haz_de_orientaci_n_Desea_continuar_div_QLabel
            ).text
        ),
        "Se restablecerán los valores predeterminados del haz de orientación. ¿Desea continuar?"
    )
    test.compare(
        normalize_text(waitForObjectExists(names.wdPopup_lbText_QLabel_6).text),
        "Sí"
    )
    test.compare(
        normalize_text(waitForObjectExists(names.wdPopup_lbText_QLabel_7).text),
        "No"
    )

    verify_login_localization("Spanish")

