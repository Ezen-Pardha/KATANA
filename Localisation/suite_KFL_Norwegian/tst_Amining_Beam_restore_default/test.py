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
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Standardinnstillingene_for_siktestr_le_vil_bli_gjenopprettet_nsker_du_fortsette_div_QLabel),
        waitForObjectExists(names.wdPopup_lbText_QLabel_7),
        waitForObjectExists(names.wdPopup_lbText_QLabel_6),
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_14))

    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Standardinnstillinger for\nsiktestråle")
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8))
 
    verify_login_localization("Norwegian")

