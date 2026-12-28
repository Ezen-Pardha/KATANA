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
        waitForObjectExists(names.wdCentral_div_style_line_height_130_De_standaardinstellingen_voor_de_emissietoon_worden_hersteld_Wilt_u_doorgaan_div_QLabel),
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))

    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Instellingen\nemissietoon")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8))
   
    verify_login_localization("Dutch")
    
