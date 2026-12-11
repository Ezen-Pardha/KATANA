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
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Aiming_Beam_defaults_will_be_restored_Do_you_wish_to_continue_div_QLabel), 
        waitForObjectExists(names.wdPopup_lbText_QLabel_6),
        waitForObjectExists(names.wdPopup_lbText_QLabel_7)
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 316, 107, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 118, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_10), 247, 44, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Aiming Beam\nDefaults")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 195, 37, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("English")

