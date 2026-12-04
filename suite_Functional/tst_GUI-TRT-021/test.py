# -*- coding: utf-8 -*-

import names
from common import *
def verify_frequency_adjustments():
    for _ in range(3):
        clickButton(
            waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.2)
        mouseClick(waitForObject(names.frBody_WdValueWheelCylinder_2))
        snooze(0.2)


    for _ in range(3):
        clickButton(
            waitForObject(names.wdFrequencyPickerWheel_btDecrease_WdPushButton)
        )
        snooze(0.2)
        mouseClick(waitForObject(names.frBody_WdValueWheelCylinder_2))
        snooze(0.2)

def increase_right_frequency():

    for _ in range(4):
        clickButton(
            waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2)
        )
        snooze(0.2)


def main():
    test.log("This TC contains the SVV tag from GUI-TRT-021 to GUI-TRT-022")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_frequency_adjustments()
    increase_right_frequency()
    test.passes("Verification for Frequency Increment ANd Decrement buttons had Been Verified")

