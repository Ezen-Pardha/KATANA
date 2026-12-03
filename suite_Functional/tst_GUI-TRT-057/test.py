# -*- coding: utf-8 -*-

import names
from common import *

def verify_treatment_standby():
    test.compare(waitForObjectExists(names.treatmentScreen_lbText_QLabel).enabled, True)
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).objectName), "lbText")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).text), "Back")

    test.compare(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).enabled, True)
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).objectName), "lbText")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).text), "Home")

    test.compare(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).enabled, True)
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).objectName), "lbText")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).text), "Aiming")


    test.compare(waitForObjectExists(names.treatmentScreen_lbIcon_WdIcon_2).enabled, True)
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbIcon_WdIcon_2).objectName), "lbIcon")

    test.compare(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).enabled, True)
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).objectName), "lbText")
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text), "Fine Particle")

    test.passes("Treatment screen controls and Pulse Mode values verified successfully.")


def main():
    test.log( "This TC contains the SVV tag from GUI-TRT-057 to GUI-TRT-066.")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_treatment_standby()

    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton))
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel), 63, 56, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2))
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2))
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2))
    test.compare(waitForObjectExists(names.treatmentScreen_lbText_QLabel).enabled, True)
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).objectName), "lbText")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).text), "Save")
