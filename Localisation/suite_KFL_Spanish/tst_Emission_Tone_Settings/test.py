
# -*- coding: utf-8 -*-

import names
from common import *


def normalize_text(text):
    return " ".join(str(text).split())


def verify_login_localization(language):

    objects = [
        waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget),
        waitForObject(names.ajustes_del_tono_de_emisi_n_TabItem),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel),
        waitForObject(names.wdLeftToneButtons_lbText_QLabel),
        waitForObject(names.wdLeftToneButtons_lbText_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_3),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_4),
        waitForObject(names.wdRightToneButtons_lbText_QLabel),
        waitForObject(names.wdRightToneButtons_lbText_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_5),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_6),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_7),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_8),
        waitForObject(names.frRightButtons_lbText_QLabel_8),
        waitForObject(names.frLeftButtons_lbText_QLabel_11),
        waitForObject(names.frLeftButtons_lbText_QLabel_10)
    ]

    expected_strings = [
        "Emission Tone Settings",
        "Auto Tone Frequency",
        "On",
        "OFF",
        "Tone Pitch",
        "Tone Frequency",
        "Auto Tone Frequency",
        "On",
        "OFF",
        "Tone Frequency",
        "Tone Pitch",
        "Right",
        "Left",
        "Restore to Defaults",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Emission Tone Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log(
        "Home >> Preset Screen >> Default >> My Preferences >> Emission Tone Settings"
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

    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Ajustes del tono \nde emisión")

    test.compare(normalize_text(
            waitForObjectExists(names.ajustes_del_tono_de_emisi_n_TabItem).text
        ),
        "Ajustes del tono de emisión"
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel).text),
        "Frecuencia de Tono automático"
    )

    test.compare(normalize_text(waitForObjectExists(names.wdLeftToneButtons_lbText_QLabel).text),
        "Encendido"
    )

    test.compare(normalize_text(waitForObjectExists(names.wdLeftToneButtons_lbText_QLabel_2).text),
        "Apagado"
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_2).text),
        "Frecuencia De tono"
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_3).text),
        "Tesitura de tono"
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_4).text),
        "Frecuencia de Tono automático"
    )

    test.compare(normalize_text(waitForObjectExists(names.wdRightToneButtons_lbText_QLabel).text),
        "Encendido"
    )

    test.compare(normalize_text(waitForObjectExists(names.wdRightToneButtons_lbText_QLabel_2).text),
        "Apagado"
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_5).text),
        "Frecuencia De tono"
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_6).text),
        "Tesitura de tono"
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_7).text),
        "Dcha."
    )

    test.compare(normalize_text(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_8).text),
        "Izq."
    )
    test.compare(normalize_text(waitForObjectExists(names.frRightButtons_lbText_QLabel_8).text),
        "Restablecer valores predeterminados"
    )

    test.compare(normalize_text(waitForObjectExists(names.frLeftButtons_lbText_QLabel_11).text),
        "Atrás"
    )

    test.compare(normalize_text(waitForObjectExists(names.frLeftButtons_lbText_QLabel_10).text),
        "Inicio"
    )

    verify_login_localization("Spanish")
    test.fail("ON was not present in the Excel strings.")
    
    
