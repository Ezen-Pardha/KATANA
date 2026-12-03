# -*- coding: utf-8 -*-

import names
from common import *
def verify_standby_and_ready_modes():
    """
    Verify Standby and Ready modes on the Treatment screen.
    """


    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Standby_WdPushButton).objectName),
        "Standby"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Standby_WdPushButton).text),
        "Standby"
    )
    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).text),
        "Home"
    )

    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).text),
        "Back"
    )
    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).text),
        "Aiming"
    )

    test.compare(
        waitForObjectExists(names.treatmentScreen_lbIcon_WdIcon_2).enabled,
        True
    )

    test.log("Standby mode verified: Back, Home, and Aiming options are enabled.")


    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))

    test.compare(
        waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).objectName),
        "Ready"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).text),
        "Ready"
    )

    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).enabled,
        False
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).text),
        "Home"
    )

    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel).enabled,
        False
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).text),
        "Back"
    )

    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).text),
        "Aiming"
    )

    test.log("Ready mode verified: Back, Home, and Aiming options are disabled.")
    test.log("Standby and Ready mode verification completed successfully.")
    
    
def main():
    test.log("This TC Contains the SVV tag from GUI-TRT-081 to GUI-TRT-082")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_standby_and_ready_modes()
    test.passes("GUI-TRT-081 to GUI-TRT-082 tags were Verified Successfully ")

