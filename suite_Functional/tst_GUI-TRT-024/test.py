# -*- coding: utf-8 -*-

import names
from common import *

def verify_pulse_energy_frequency_ready_standby():


    test.compare(
        waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton).objectName),
        "btIncrease"
    )


    for _ in range(3):
        clickButton(
            waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.2)
        mouseClick(waitForObject(names.frBody_WdValueWheelCylinder))

    for _ in range(2):
        clickButton(
            waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
        )
        snooze(0.2)
        mouseClick(waitForObject(names.frBody_WdValueWheelCylinder_2))
        
    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2)
    )
    mouseClick(waitForObject(names.frBody_WdValueWheelCylinder_3))

    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2)
    )
    mouseClick(waitForObject(names.frBody_WdValueWheelCylinder_4))

    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))

    test.compare(
        waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).checked,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).objectName),
        "Ready"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).text),
        "Ready"
    )
    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).enabled,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).text),
        "Aiming"
    )

    clickButton(waitForObject(names.treatmentScreen_Standby_WdPushButton))
    test.compare(
        waitForObjectExists(names.treatmentScreen_Standby_WdPushButton).checked,
        True
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Standby_WdPushButton).objectName),
        "Standby"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_Standby_WdPushButton).text),
        "Standby"
    )

    test.compare(
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).enabled,
        False
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).objectName),
        "lbText"
    )
    test.compare(
        str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).text),
        "Aiming"
    )

    test.passes("Pulse Energy, Frequency, Ready, and Standby checks completed successfully.")


def main():
    test.log("This TC contains the SVV tag from GUI-TRT-024 to GUI-TRT-027")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pulse_energy_frequency_ready_standby()
    try:
        context = currentApplicationContext()
        context.detach()
        snooze(3)
        test.log("AUT context detached")
    except Exception as error:
        test.log("Error while closing AUT: " + str(error))
    startApplication("katana")
    snooze(2)

    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    navigate_to_lithotripsy_renal_stone()

    test.compare(waitForObjectExists(names.treatmentScreen_Error_WdPushButton).checked, False)
    test.compare(str(waitForObjectExists(names.treatmentScreen_Error_WdPushButton).objectName), "Error")
    test.compare(str(waitForObjectExists(names.treatmentScreen_Error_WdPushButton).text), "Error")
    test.fail("Aiming Beam button is not turned off in Standby mode.")

