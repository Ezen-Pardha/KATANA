# -*- coding: utf-8 -*-

import names
from common import *

def verify_pulse_energy_frequency_limits():

    for _ in range(11):
        clickButton(
            waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.2)

   

    test.compare(
        str(waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton).objectName),
        "btIncrease"
    )

   
    for _ in range(11):
        clickButton(
            waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton)
        )
        snooze(0.2)

   
    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton).enabled,
        False
    )
    test.compare(
        str(waitForObjectExists(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton).objectName),
        "btDecrease"
    )

    test.compare(
        waitForObjectExists(names.wdFrequencyPickerWheel_btDecrease_WdPushButton).enabled,
        False
    )
    test.compare(
        str(waitForObjectExists(names.wdFrequencyPickerWheel_btDecrease_WdPushButton).objectName),
        "btDecrease"
    )
    for _ in range(3):
        clickButton(
            waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.2)

    test.compare(
        str(waitForObjectExists(names.wdFrequencyPickerWheel_btIncrease_WdPushButton).objectName),
        "btIncrease"
    )

    
    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton_2).enabled,
        False
    )
    test.compare(
        str(waitForObjectExists(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton_2).objectName),
        "btDecrease"
    )

   
    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2)
    )
    snooze(0.2)

    test.compare(
        str(waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2).objectName),
        "btIncrease"
    )

    test.compare(
        str(waitForObjectExists(names.wdFrequencyPickerWheel_btDecrease_WdPushButton_2).objectName),
        "btDecrease"
    )

    for _ in range(4):
        clickButton(
            waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2)
        )
        snooze(0.2)



    test.compare(
        str(waitForObjectExists(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2).objectName),
        "btIncrease"
    )

    

    
def main():
    test.log("This TC contains the SVV tag from GUI-TRT-023")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pulse_energy_frequency_limits()
    test.passes("Pulse Energy and Frequency minimum and maximum limits verified.")


