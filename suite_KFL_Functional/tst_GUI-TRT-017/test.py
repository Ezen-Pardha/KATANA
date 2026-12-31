# -*- coding: utf-8 -*-

import names
from common import *
def verify_pulse_energy_frequency_drag_limits():
    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton).enabled,
        False
    )

    pulse_energy_drags = [
        (258, 114, -175, 5),
        (250, 87, -122, 4),
        (271, 86, -173, 8),
        (239, 89, -126, 4),
        (264, 84, -171, 6),
        (274, 82, -157, 2),
        (261, 70, -199, 0),
        (275, 71, -190, 3)
    ]

    for x, y, dx, dy in pulse_energy_drags:
        mouseDrag(
            waitForObject(names.frBody_WdValueWheelCylinder),
            x, y, dx, dy, 1, Qt.LeftButton
        )


    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton).enabled,
        False
    )
    test.compare(
        waitForObjectExists(names.wdFrequencyPickerWheel_btDecrease_WdPushButton).enabled,
        False
    )

    frequency_drags = [
        (222, 97, -142, 3),
        (234, 96, -132, 10),
        (258, 97, -135, 8)
    ]

    for x, y, dx, dy in frequency_drags:
        mouseDrag(
            waitForObject(names.frBody_WdValueWheelCylinder_2),
            x, y, dx, dy, 1, Qt.LeftButton
        )

    test.compare(
        waitForObjectExists(names.wdFrequencyPickerWheel_btIncrease_WdPushButton).enabled,
        False
    )
    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton_2).enabled,
        False
    )


    mouseDrag(
        waitForObject(names.frBody_WdValueWheelCylinder_3),
        230, 120, -174, 16, 1, Qt.LeftButton
    )

    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2).enabled,
        True
    )
    test.compare(
        waitForObjectExists(names.wdFrequencyPickerWheel_btDecrease_WdPushButton_2).enabled,
        False
    )

    frequency_right_drags = [
        (256, 71, -113, 16),
        (252, 81, -104, 9),
        (287, 83, -118, 16),
        (289, 81, -148, 0)
    ]

    for x, y, dx, dy in frequency_right_drags:
        mouseDrag(
            waitForObject(names.frBody_WdValueWheelCylinder_4),
            x, y, dx, dy, 1, Qt.LeftButton
        )

    test.compare(
        waitForObjectExists(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2).enabled,
        False
    )


def main():
    test.log("This TC contains the SVV tag from GUI-TRT-017 to GUI-TRT-018")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pulse_energy_frequency_drag_limits()
    test.passes("Wheel Picker verification Was Successful")

