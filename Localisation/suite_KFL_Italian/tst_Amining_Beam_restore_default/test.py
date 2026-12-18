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

   

        waitForObjectExists(names.wdPopup_lbTitle_WdLabel),
        waitForObjectExists(
            names.wdCentral_div_style_line_height_130_Le_impostazioni_predefinite_del_raggio_di_puntamento_verranno_ripristinate_Vuoi_continuare_div_QLabel
        ),

        waitForObjectExists(names.wdPopup_lbText_QLabel_7),
        waitForObjectExists(names.wdPopup_lbText_QLabel_6)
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

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Impostazioni predefinite\ndel raggio\ndi puntamento")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8))
    
    test.compare(str(waitForObjectExists(names.wdPopup_lbTitle_WdLabel).text), "Ripristinare le impostazioni predefinite?")

    verify_login_localization("Italian")

