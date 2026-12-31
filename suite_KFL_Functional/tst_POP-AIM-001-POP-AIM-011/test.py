# -*- coding: utf-8 -*-

import names
import re
from common import *

def get_intensity_value():

    intensity_text = str(
        waitForObjectExists(names.frBody_lbValue_QLabel_6).text
    )

    match = re.search(r'\d+', intensity_text)

    if match:
        intensity_value = float(match.group(0))

        test.log("Current intensity: {}".format(intensity_text))

        return intensity_value

    test.fail(
        "Unable to read intensity value from display: {}".format(
            intensity_text
        )
    )

    return None


def verify_aiming_beam():

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_5))
    snooze(2)

    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_7).text), "Aiming Beam")
    test.compare(str(waitForObjectExists(names.wdCentral_text_QLabel_2).text), "Intensity")
    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_6).text), "OFF")
    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel).text), "Blink")
    test.compare(str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_5).text), "Continuous")

    initial_intensity = get_intensity_value()

    test.log("Initial intensity: {}".format(initial_intensity))
    test.log("Verify intensity increases by 1 with each click")

    clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton_8))
    snooze(1)

    increased_intensity = get_intensity_value()

    test.compare(
        increased_intensity,
        initial_intensity + 1.0,
        "Intensity should increase by 1"
    )


    test.log("Verify intensity decreases by 1 with each click")

    clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton_8))
    snooze(1)

    decreased_intensity = get_intensity_value()

    test.compare(
        decreased_intensity,
        increased_intensity - 1.0,
        "Intensity should decrease by 1"
    )

    test.log("Increase intensity until maximum value is reached")

    increase_button = waitForObjectExists(
        names.wdCentral_btIncrease_WdPushButton_8
    )

    while increase_button.enabled:

        previous_intensity = get_intensity_value()

        clickButton(increase_button)
        snooze(1)

        current_intensity = get_intensity_value()

        test.compare(
            current_intensity,
            previous_intensity + 1.0,
            "Intensity should increase by 1"
        )

    test.compare(
        waitForObjectExists(
            names.wdCentral_btIncrease_WdPushButton_8
        ).enabled,
        False
    )

    test.log(
        "Maximum intensity reached: {}".format(get_intensity_value())
    )
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel))
    snooze(1)

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_16))
    snooze(1)

    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_3))
    snooze(1)

    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel))
    snooze(1)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_22))
    snooze(1)

    test.compare(
        str(waitForObjectExists(names.wdPopup_text_QLabel_8).text),
        "Aiming Beam Verification"
    )

    test.compare(
        str(waitForObjectExists(
            names.wdCentral_div_style_line_height_130_Please_confirm_that_you_would_like_to_turn_off_the_aiming_beam_div_QLabel
        ).text),
        '<div style="line-height:130%">Please confirm that you would like to turn off the aiming beam.</div>'
    )

    test.compare(
        str(waitForObjectExists(names.wdPopup_lbText_QLabel_23).text),
        "Cancel"
    )

    test.compare(
        str(waitForObjectExists(names.wdPopup_lbText_QLabel_24).text),
        "OK"
    )

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_24))
    snooze(1)

    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_3))
    snooze(1)

    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_6))
    snooze(1)

    sendEvent(
        "QMouseEvent",
        waitForObject(names.wdPopup_lbIcon_WdIcon_17),
        QEvent.MouseButtonPress,
        102, 31,
        Qt.LeftButton,
        1,
        0
    )

    sendEvent(
        "QMouseEvent",
        waitForObject(names.wdPopup_lbIcon_WdIcon_17),
        QEvent.MouseButtonRelease,
        102, 31,
        Qt.LeftButton,
        0,
        0
    )


def main():

    test.log("This Test case contains the SVV tags POP-AIM-001 to POP-AIM-011")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_aiming_beam()
    test.log("Decrease intensity until minimum value is reached")
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_5))
    snooze(1)
    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel))
    snooze(1)

    decrease_button = waitForObjectExists(
        names.wdCentral_btDecrease_WdPushButton_8
    )

    while decrease_button.enabled:

        previous_intensity = get_intensity_value()

        clickButton(decrease_button)
        snooze(1)

        current_intensity = get_intensity_value()

        test.compare(
            current_intensity,
            previous_intensity - 1.0,
            "Intensity should decrease by 1"
        )

    test.log(
        "Minimum intensity reached: {}".format(get_intensity_value())
    )

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_22))
    snooze(1)
    test.passes("Checking the Aiming Pop-ups and Modes was Successfully Done")
    
    
    