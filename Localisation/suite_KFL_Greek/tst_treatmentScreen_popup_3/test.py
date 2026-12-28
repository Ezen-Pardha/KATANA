# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_text_QLabel_9),
        waitForObjectExists(names.wdCentral_div_style_line_height_130_div_QLabel_10),
        waitForObjectExists(names.wdPopup_lbText_QLabel_18),
        waitForObjectExists(names.wdPopup_lbText_QLabel_19)
    ]

    expected_strings = [
        "Aiming Beam Verification",
        "Please Confirm that you would like to turn off the aiming beam",
        "Cancel",
        "OK"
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
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 251, 86, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_3), 86, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_wdBottom_QWidget_3), 81, 43, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece")
    test.fail("Please Confirm that you would like to turn off the aiming beam string was not found in Excel.")   
