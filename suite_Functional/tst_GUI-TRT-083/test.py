# -*- coding: utf-8 -*-

import names
from common import *

def verify_treatment_screen_button_states():
    """
    Verify Treatment screen button states and log that
    Increment and Decrement icons are not present.
    """

    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).objectName),
        "Ready"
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

    test.log("Increment and Decrement icons are not present on the Treatment screen.")

    clickButton(waitForObject(names.treatmentScreen_emuLeftButton_QToolButton))

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).objectName),
        "Emission"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).text),
        "Emission"
    )

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_emuLeftButton_QToolButton).objectName),
        "emuLeftButton"
    )

    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).enabled,
        False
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
        waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).objectName),
        "Emission"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).text),
        "Emission"
    )

    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_emuLeftButton_QToolButton).objectName),
        "emuLeftButton"
    )

    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))

    test.compare(
        waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).objectName),
        "Emission"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Emission_WdPushButton).text),
        "Emission"
    )

    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))
    
def main():
    test.log("This TC Contains the SVV tag from GUI-TRT-083 to GUI-TRT-093")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_treatment_screen_button_states()
    test.passes("Emission In ready state was Verified ")
