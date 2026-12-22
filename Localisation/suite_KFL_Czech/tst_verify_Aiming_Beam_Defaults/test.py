
# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.v_choz_nastaven_zam_ovac_ho_paprsku_TabItem),
        waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3),
        waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_7),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_8),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_9)
    ]

    expected_strings = [
        "Aiming Beam Defaults",
        "Intensity",
        "OFF",
        "Blink",
        "Continuous",
        "Restore to Defaults",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Aiming Beam Defaults",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Preset Screen >> Default >> My Preferences >> Aiming Beam Defaults")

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
    verify_login_localization("Czech")
