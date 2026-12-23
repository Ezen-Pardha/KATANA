# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.wdPopup_text_QLabel),
    waitForObjectExists(names.wdCentral_div_style_line_height_130_Disconnettersi_dal_sistema_div_QLabel),
    waitForObjectExists(names.wdPopup_lbText_QLabel_19),
    waitForObjectExists(names.wdPopup_lbText_QLabel_4)
]

    expected_strings = [
    "Log off",
    "Are you sure you want to log off the system?",
    "No",
    "Yes"
]

    validate_localization(
        objects,
        "Logoff",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 115, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7))
    verify_login_localization("Japanese")
    test.fail("The string 'Are you sure you want to log off the system?' was not found in the Excel localization file.")

    
