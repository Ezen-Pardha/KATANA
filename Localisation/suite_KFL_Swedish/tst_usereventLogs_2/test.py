# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_23),
        waitForObjectExists(names.datum_Tid_HeaderViewItem_2),
        waitForObjectExists(names.felkod_HeaderViewItem),
        waitForObjectExists(names.felbeskrivning_HeaderViewItem),
        waitForObjectExists(names.tvLog_0_2_QModelIndex),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_31),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_32),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_17)
    ]

    expected_strings = [
        "Settings > User Event Logs",
        # "Date Time",
        "Error Code",
        "Error Description",
        " Please restart the system. Contact manufacturer if the error persists.",
        "Back",
        "Home",
        "Export Logs"
    ]

    validate_localization(
        objects,
        "User Event Logs",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home >> Settings>>User event Logs")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 75, 42, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 169, 24, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("The string 'Date Time' is not found in the Excel")
