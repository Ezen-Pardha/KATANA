# -*- coding: utf-8 -*-

import names
from common import *

def verify_pedal_and_increment_values():
    test.imagePresent("left_pedal")
    test.imagePresent("right_pedal")

    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    snooze(0.5)
    test.imagePresent("before_increment")

    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    snooze(0.5)
    snooze(0.5)
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    snooze(0.5)
    test.imagePresent("after_increment")

    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    snooze(0.5)
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    snooze(0.5)
    test.imagePresent("frequency_before_increment")

    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    snooze(0.5)
    test.imagePresent("frequency_after_increment")

    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2))
    snooze(0.5)
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2))
    snooze(0.5)
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2))


def main():
    test.log("This TC contains SVV tags from GUI-TRT-001 to GUI-TRT-003")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pedal_and_increment_values()


    test.passes("SVV tags from GUI-TRT-001 to GUI-TRT-003 had verified Successfully")
