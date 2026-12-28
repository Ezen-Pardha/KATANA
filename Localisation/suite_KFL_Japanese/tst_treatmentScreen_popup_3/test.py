# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
    
        waitForObjectExists(names.wdPopup_lbTitle_WdLabel_2),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_div_QLabel_4),
        waitForObjectExists(names.wdPopup_lbText_QLabel_11),
        waitForObjectExists(names.wdPopup_lbText_QLabel_10)
    ]
    
    expected_strings = [
        "Aiming Beam verification",
        "Please Confirm that you would like to turn off the aiming beam",
        "ok",
        "Cancel"
    ]

    validate_localization(
        objects,
        "Amining Beam Verify",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3))
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_4), 182, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_22), 92, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2), 79, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_4), 54, 63, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_wdBottom_QWidget_3), 57, 42, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Japanese")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")
    

    
