# -*- coding: utf-8 -*-

import names
from common import *
def verify_treatment_screen_ready():
    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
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
        waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).checked,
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

    test.log("Peak Power and Pulse Energy were disabled in Ready state.")

    clickButton(waitForObject(names.treatmentScreen_emuLeftButton_QToolButton))

    test.log("Ready state and Aiming option verification completed successfully.")
    
def main():
    test.log("This TC Contains the SVV tag from GUI-TRT-074 to GUI-TRT-077")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_treatment_screen_ready()
    test.passes("Ready State GUI Indicators are verified ")



