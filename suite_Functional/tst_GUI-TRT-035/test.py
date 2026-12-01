# -*- coding: utf-8 -*-

import names
from common import *

def verify_preset_names():
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel).text),
        "Dusting"
    )

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    )

    test.ocrTextPresent("Modified", {"occurrence": 2})

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel_3).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel_3).text),
        "Fragmentation"
    )

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2)
    )

    test.ocrTextPresent("Modified", {"occurrence": 3})

    test.passes("Dusting and Fragmentation modified states verified successfully.")

def main():
    test.log( "This TC contains the SVV tag from GUI-TRT-035 to GUI-TRT-044.")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_preset_names()
    test.passes("Fiber information, Fiber icon, Foot Pedal icon, and Low Battery icon "
    "are unavailable on the emulator and cannot be verified in this test execution.")


