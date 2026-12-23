# -*- coding: utf-8 -*-

import names
from common import *
def verify_aiming_beam_settings():
    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_3))

    test.compare(
        waitForObjectExists(names.wdPopup_wdHeader_QWidget_2).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.wdPopup_wdHeader_QWidget_2).objectName),
        "wdHeader"
    )

    test.compare(
        str(waitForObjectExists(names.wdPopup_text_QLabel_3).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.wdPopup_text_QLabel_3).text),
        "Aiming Beam"
    )

    test.compare(
        str(waitForObjectExists(names.wdCentral_text_QLabel_2).objectName),
        "text"
    )
    test.compare(
        str(waitForObjectExists(names.wdCentral_text_QLabel_2).text),
        "Intensity"
    )
    test.compare(
        str(waitForObjectExists(names.wdRadioButtons_OFF_WdToolButton).text),
        "OFF"
    )
    test.compare(
        str(waitForObjectExists(names.wdRadioButtons_Blink_WdToolButton).text),
        "Blink"
    )
    test.compare(
        str(waitForObjectExists(names.wdRadioButtons_Continuous_WdToolButton).text),
        "Continuous"
    )
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_7))

    

def main():
    test.log( "This TC contains the SVV tag from GUI-TRT-046 to GUI-TRT-048.")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()

    verify_aiming_beam_settings()
    test.passes("Aiming Beam settings verified successfully.")


