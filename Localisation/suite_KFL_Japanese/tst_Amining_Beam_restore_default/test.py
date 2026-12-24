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
        waitForObjectExists(
            names.wdCentral_div_style_line_height_130_div_QLabel_2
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

    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))

    setWindowState(waitForObject(names.o_ScreenSwitcher), WindowState.Minimize)
    setWindowState(waitForObject(names.o_ScreenSwitcher, 32323), WindowState.Normal)
    mouseClick(waitForObject(names.qt_tabwidget_stackedwidget_UserSettingsWidget_UserSettingsWidget, 125253), 969, 386, Qt.NoModifier, Qt.LeftButton)
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "エイミングビーム\n")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8))
   
    verify_login_localization("Japanese")

