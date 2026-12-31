# -*- coding: utf-8 -*-

import names
from common import *


def verify_treatment_logs_navigation():
    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_4).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_4).text),
        "Settings > Treatment Logs"
    )
    test.log("Treatment Logs screen displayed successfully.")
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))

    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text),
        "Settings"
    )
    test.log("Navigated back to Settings successfully.")

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))

    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text),
        "Home"
    )
    test.log("Navigated to Home screen successfully.")
    settings_to_treatment_logs()
    test.compare(
        str(waitForObjectExists(names.frRightButtons_lbText_QLabel_5).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.frRightButtons_lbText_QLabel_5).text),
        "Export Logs"
    )
    test.log("Export Logs option is displayed successfully.")

    mouseClick(waitForObject(names.date_Time_HeaderViewItem))

    test.compare(
        waitForObjectExists(names.tvLog_QScrollBar).visible,
        True
    )

    scrollTo(waitForObject(names.tvLog_QScrollBar), 0)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)

    test.log("Treatment Logs scrollbar is visible and scrolling is working successfully.")

def main():
    test.log("This TC Contains the SVV tag from GUI-TLG-001 to GUI-TLG-006")
    select_wired_footswitch()
    settings_to_treatment_logs()
    verify_treatment_logs_navigation()
    test.passes("Successfully Verifed Treatment Logs Screen")
