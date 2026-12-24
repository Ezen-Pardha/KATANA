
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

        # test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_div_QLabel).text), "<div style=\"line-height:130%\">システム設定がデフォルトに戻ります。続行しますか?</div>")
        # test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_3).text), "デフォルトに戻しますか?")
        # test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_7).text), "不可")
        # test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_6).text), "可")

        waitForObjectExists(
            names.wdCentral_div_style_line_height_130_div_QLabel
        ),
        waitForObjectExists(names.wdPopup_lbText_QLabel_7),
        waitForObjectExists(names.wdPopup_lbText_QLabel_6)
    ]

    expected_strings = [
        "Restore to Defaults?",
        "System Settings defaults will be restored. Do you wish to continue?",
        "Yes",
        "No"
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8))
    
   

    verify_login_localization("Japanese")
