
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

        # test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_3).text), "Ripristinare le impostazioni predefinite?")
        # test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Le_impostazioni_predefinite_di_sistema_verranno_ripristinate_Vuoi_continuare_div_QLabel).text), "<div style=\"line-height:130%\">Le impostazioni predefinite di sistema verranno ripristinate. Vuoi continuare?</div>")
        # test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_6).text), "Sì")
        
        waitForObjectExists(
            names.wdCentral_div_style_line_height_130_Le_impostazioni_predefinite_di_sistema_verranno_ripristinate_Vuoi_continuare_div_QLabel
        ),
        waitForObjectExists(names.wdPopup_lbText_QLabel_6)
    ]

    expected_strings = [
        "Restore to Defaults?",
        "System Settings defaults will be restored. Do you wish to continue?",
        "Yes"
    ]

    validate_localization(
        objects,
        "System Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log(
        "Home >> Preset Screen >> Default >> My Preferences >> "
        "System Settings >> Restore Defaults Popup"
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
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8))
    
   

    verify_login_localization("Italian")
