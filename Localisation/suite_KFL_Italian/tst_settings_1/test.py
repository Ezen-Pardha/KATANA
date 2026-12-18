# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_2),
    waitForObjectExists(names.settingsScreen_text_QLabel),
    waitForObjectExists(names.wdScrollArea_text_QLabel_6),
    waitForObjectExists(names.wdScrollArea_text_QLabel_5),
    waitForObjectExists(names.wdScrollArea_text_QLabel_2),
    waitForObjectExists(names.wdScrollArea_text_QLabel_3),
    waitForObjectExists(names.wdScrollArea_text_QLabel_4),
    waitForObjectExists(names.wdScrollArea_text_QLabel)
]
    
    expected_strings = [
    "Settings",
    "Choose topic for specific settings:",
    "Add/edit physicians",
    "Add/edit presets",
    "System Setup",
    "Wireless pedal",
    "Treatment logs",
    "Reset counters"
]
    validate_localization(
        objects,
        "Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings")
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    
    # test.compare(" ".join(str(waitForObjectExists(names.wdScrollArea_text_QLabel_6).text).split()), "Añadir/editar médicos")
    # test.compare(" ".join(str(waitForObjectExists(names.wdScrollArea_text_QLabel_5).text).split()), "Añadir/editar Preajustes")
    # test.compare(" ".join(str(waitForObjectExists(names.wdScrollArea_text_QLabel_2).text).split()), "Configuración del sistema")
    # test.compare(" ".join(str(waitForObjectExists(names.wdScrollArea_text_QLabel_3).text).split()), "Pedal inalámbrico")
    # test.compare(" ".join(str(waitForObjectExists(names.wdScrollArea_text_QLabel_4).text).split()), "Registro de tratamientos")
    

    verify_login_localization("Italian") 
    
    
    
