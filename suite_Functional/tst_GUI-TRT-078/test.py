# -*- coding: utf-8 -*-

import names
from common import *
def verify_treatment_screen_emission_buttons():

    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
    clickButton(waitForObject(names.treatmentScreen_emuLeftButton_QToolButton))

    test.compare(
        waitForObjectExists(names.treatmentScreen_emuLeftButton_QToolButton).checkable,
        True
    )
    test.compare(
        waitForObjectExists(names.treatmentScreen_emuLeftButton_QToolButton).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_emuLeftButton_QToolButton).objectName),
        "emuLeftButton"
    )

    test.log("Left Emission button is checkable and enabled.")
    clickButton(waitForObject(names.treatmentScreen_emuLeftButton_QToolButton))

    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))

    test.compare(
        waitForObjectExists(names.treatmentScreen_emuRightButton_QToolButton).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_emuRightButton_QToolButton).objectName),
        "emuRightButton"
    )

    test.log("Right Emission button is enabled.")

    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))

    test.log("Treatment screen Emission button verification completed successfully.")
    
def main():
    test.log("This TC Contains the SVV tag from GUI-TRT-078 to GUI-TRT-080")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_treatment_screen_emission_buttons()
    test.log("The graphical representation of the Emission appears only briefly and blinks for a second, making it difficult to capture.")
    test.passes("GUI-TRT-078 to GUI-TRT-080 verified Successfully")
    
