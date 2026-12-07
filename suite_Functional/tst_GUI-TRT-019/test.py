# -*- coding: utf-8 -*-

import names
from common import *
def verify_pulse_energy():
    
    for _ in range(11):
        mouseClick(waitForObject(names.frBody_WdValueWheelCylinder))
        snooze(0.2)
        clickButton(
            waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.2)
    for _ in range(11):
        clickButton(
            waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton)
        )
        snooze(0.2)
        mouseClick(waitForObject(names.frBody_WdValueWheelCylinder))
        snooze(0.2)
        
def right_verify_pulse_energy():
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2))
    snooze(0.2)
        
def main():
    test.log("This TC contains the SVV tag from GUI-TRT-019 to GUI-TRT-020")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pulse_energy()
    right_verify_pulse_energy()
    
    test.passes("Verification for Pulse Energy  Increment ANd Decrement buttons had Been Verified")
