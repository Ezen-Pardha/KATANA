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
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Les_valeurs_par_d_faut_du_faisceau_de_vis_e_vont_tre_restaur_es_Voulez_vous_continuer_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_6),
        waitForObjectExists(names.wdPopup_lbText_QLabel_7)
    ]

    expected_strings = [
        "Restore to Defaults?",
        "Emission Tone Settings defaults will be restored. Do you wish to continue?",
        "Yes",
        "No"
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
        "Home >> Preset Screen >> Default >> My Preferences >> "
        "Emission Tone Settings >> Restore Defaults Popup"
    )

    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Valeurs par\ndéfaut du\nfaisceau de\nvisée")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8))
   
    verify_login_localization("French")
