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
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Emission_Tone_Settings_defaults_will_be_restored_Do_you_wish_to_continue_div_QLabel),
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 316, 107, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 118, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10), 247, 44, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Emission Tone\nSettings")
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 124, 11, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English")
