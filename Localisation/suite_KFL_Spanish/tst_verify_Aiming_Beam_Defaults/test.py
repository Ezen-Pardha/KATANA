
# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.userPreferensesScreen_wdTabWidget_WdTabWidget),
        waitForObjectExists(names.haz_de_orientaci_n_predeterminado_TabItem),
        waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_8),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_11),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_10)
    ]

    expected_strings = [
        "Aiming Beam Defaults",
        "Intensity",
        "OFF",
        "Blink",
        "Continuous",
        "Restore to Defaults",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Aiming Beam Defaults",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Preset Screen >> Default >> My Preferences >> Aiming Beam Defaults")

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

    actual = str(waitForObjectExists(
        names.haz_de_orientaci_n_predeterminado_TabItem
    ).text)

    test.compare(" ".join(actual.split()),
        "Haz de orientación predeterminado"
    )

    test.compare(str(waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel).text),
        "Intensidad"
    )

    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel).text),
        "APAGADO"
    )

    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2).text),
        "Intermitente"
    )

    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3).text),
        "Continuo"
    )

    test.compare(str(waitForObjectExists(names.frRightButtons_lbText_QLabel_8).text),
        "Restablecer valores predeterminados"
    )

    test.compare(str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_11).text),
        "Atrás"
    )

    test.compare(str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_10).text),
        "Inicio"
    )
    verify_login_localization("Spanish")
