# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
  
        waitForObjectExists(names.o_TabItem),
        waitForObjectExists(names.userSettingsWidget_text_QLabel),
        waitForObjectExists(names.userSettingsWidget_text_QLabel_2),
        waitForObjectExists(names.userSettingsWidget_text_QLabel_3),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_11),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_10),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_8),
        waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel_2),
        waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel),
        waitForObjectExists(names.o_TabItem_2),
        waitForObjectExists(names.o_TabItem_3)

      
    ]

    expected_strings = [
        "System Settings",
        "Aiming Beam Defaults",
        "Emission Tone Settings",
        "Brightness",
        "Volume",
        "Screen Clicks",
        "Disabled",
        "Enabled",
        "Restore to Defaults",
        "Home",
        "Back"
    ]

    validate_localization(
        objects,
        "System Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Preset Screen >> Default >> My Preferences >> System Settings")

    select_wired_footswitch()
    settings_to_languages()
    
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    

    # test.compare(" ".join(str(waitForObjectExists(names.ajustes_del_sistema_TabItem).text).split()),
    #     "Ajustes del sistetma"
    # )
    #
    # test.compare(" ".join(str(waitForObjectExists(names.haz_de_orientaci_n_predeterminado_TabItem).text).split()),
    #     "Haz de orientación predeterminado"
    # )
    #
    # test.compare(" ".join(str(waitForObjectExists(names.ajustes_del_tono_de_emisi_n_TabItem).text).split()),
    #     "Ajustes del tono de emisión"
    # )
    # test.compare(str(waitForObjectExists(names.userSettingsWidget_text_QLabel).text),
    #     "Brillo"
    # )
    #
    # test.compare(str(waitForObjectExists(names.userSettingsWidget_text_QLabel_2).text),
    #     "Volumen"
    # )
    #
    # test.compare(str(waitForObjectExists(names.userSettingsWidget_text_QLabel_3).text),
    #              "Clics en pantalla"
    # )
    #
    # test.compare(str(waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel).text),
    #     "Desactivado"
    # )
    #
    # test.compare(str(waitForObjectExists(names.sbScreenClickButtons_lbText_QLabel_2).text),
    #     "Activado"
    # )
    #
    # test.compare(str(waitForObjectExists(names.frRightButtons_lbText_QLabel_8).text),
    #     "Restablecer valores predeterminados"
    # )
    #
    # test.compare(str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_10).text),
    #     "Inicio"
    # )
    #
    # test.compare(str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_11).text),
    #     "Atrás"
    # )

    verify_login_localization("Jpanese")
