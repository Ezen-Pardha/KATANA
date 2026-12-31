# -*- coding: utf-8 -*-

import names
from common import *

def verify_pulse_energy_and_frequency():
    for _ in range(11):
        clickButton(
            waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.5)

    for _ in range(3):
        clickButton(
            waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.5)
    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton).enabled,
        False
    )

    test.compare(
        waitForObjectExists(names.wdFrequencyPickerWheel_btIncrease_WdPushButton).enabled,
        False
    )


def main():
    verify_pulse_energy_and_frequency()
def main():
    test.log( "This TC contains the SVV tag from GUI-TRT-049 to GUI-TRT-050.")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pulse_energy_and_frequency()
    test.log("The emulator does not have a foot switch.And Blinking can't be Automated ")
    test.passes("GUI-TRT-049 to GUI-TRT-050 verified Successfully")


