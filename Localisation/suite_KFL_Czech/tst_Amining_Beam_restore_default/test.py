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
        waitForObjectExists(names.wdCentral_div_style_line_height_130_Bude_obnoveno_v_choz_nastaven_zam_ovac_ho_paprsku_Chcete_pokra_ovat_div_QLabel), 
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
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 305, 102, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_6), 138, 85, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 151, 47, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Výchozí nastavení\nzaměřovacího paprsku")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 195, 37, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")

