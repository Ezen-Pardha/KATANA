# -*- coding: utf-8 -*-

import names
from common import *

def verify_treatment_screen():

    test.imagePresent("treatment_screen_left")

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel).text),
        "Dusting"
    )

    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    test.ocrTextPresent("Modified", { "occurrence": 2 })

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel_4).objectName),
        "text"
    )
    test.imagePresent("treatment_page_right")

    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel_3).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_text_QLabel_3).text),
        "Fragmentation"
    )

    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2))

    test.ocrTextPresent("Modified", { "occurrence": 3 })

    test.passes("Treatment screen images, Dusting, and Fragmentation settings verified successfully.")


def main():
   test.log( "This TC contains the SVV tag from GUI-TRT-044 to GUI-TRT-045.")
   select_wired_footswitch()
   navigate_to_lithotripsy_renal_stone()
   verify_treatment_screen()
   test.passes("GUI-TRT-044 to GUI-TRT-045 verified Successfully")
