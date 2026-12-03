# -*- coding: utf-8 -*-

import names
from common import *


def verify_fiber_and_emission_log_columns():

    mouseClick(waitForObject(names.date_Time_HeaderViewItem))

    sendEvent(
        "QMouseEvent",
        waitForObject(names.tvLog_QHeaderView),
        QEvent.MouseButtonPress, 2, 10,
        Qt.LeftButton, 1, 0
    )

    sendEvent(
        "QMouseEvent",
        waitForObject(names.date_Time_HeaderViewItem),
        QEvent.MouseButtonRelease, 3, 10,
        Qt.LeftButton, 0, 0
    )

    test.compare(
        waitForObjectExists(names.fiber_Serial_Number_HeaderViewItem).text,
        "Fiber Serial\nNumber"
    )

    test.compare(
        waitForObjectExists(names.fiber_Size_HeaderViewItem).text,
        "Fiber Size"
    )

    test.compare(
        waitForObjectExists(names.fiber_Use_HeaderViewItem).text,
        "Fiber\nUse"
    )

    test.log("Fiber Information columns verified successfully: Fiber Serial Number, Fiber Size, Fiber Use.")

    test.compare(
        waitForObjectExists(names.total_Laser_Time_mm_ss_HeaderViewItem).text,
        "Total Laser\nTime mm:ss"
    )

    test.compare(
        waitForObjectExists(names.total_Laser_Time_mm_ss_HeaderViewItem).text,
        "Total Laser\nTime mm:ss"
    )

    test.compare(
        waitForObjectExists(names.total_Pulses_HeaderViewItem).text,
        "Total Pulses"
    )

    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)

    test.compare(
        waitForObjectExists(names.total_Energy_kJ_HeaderViewItem).text,
        "Total Energy\nkJ"
    )

    test.log("Emission-related columns verified successfully: Total Laser Time, Total Pulses, Total Energy.")

    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)

    test.compare(
        waitForObjectExists(names.tvLog_QHeaderView).visible,
        True
    )

   

def main():
    test.log("This Test case Contain the SVV tag GUI-TLG-007 to GUI-TLG-009")
    select_wired_footswitch()
    settings_to_treatment_logs()
    verify_fiber_and_emission_log_columns()
    test.log("Fiber and Emission information columns are displayed successfully in the Log table.")

    
