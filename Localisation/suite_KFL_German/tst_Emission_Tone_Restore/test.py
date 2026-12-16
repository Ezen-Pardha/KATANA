# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel_3),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Die_Standardeinstellungen_f_r_die_Emissionst_ne_werden_wiederhergestellt_M_chten_Sie_fortfahren_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_6),
    waitForObjectExists(names.wdPopup_lbText_QLabel_7)
]
    
    expected_strings = [
    "Restore to Defaults?",
    "emission tone settings defaults will be restored. Do you wish to continue?",
    "No",
    "Yes"
]    
    validate_localization(
        objects,
        "Emission Tone",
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

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.physicianPresetsScreen_wdToolBar_WdToolBar))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Einstellungen für\nEmissionstöne")
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8))
    verify_login_localization("German")


    
