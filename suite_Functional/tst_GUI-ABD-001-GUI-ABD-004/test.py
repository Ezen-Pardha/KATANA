# -*- coding: utf-8 -*-
import names
from common import *

def verify_aiming_beam_defaults():

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))

    test.compare(
        str(waitForObjectExists(names.individualPresetScreen_text_QLabel_2).text),
        "Please select a physician"
    )

    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_10).text),
        "Set Up Treatment"
    )

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12))

    clickTab(
        waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget),
        "Aiming Beam\nDefaults"
    )

    test.compare(
        str(waitForObjectExists(names.aiming_Beam_Defaults_TabItem).text),
        "Aiming Beam\nDefaults"
    )

    test.compare(
        str(waitForObjectExists(names.aimingBeamSettingsWidget_text_QLabel).text),
        "Intensity"
    )

    test.compare(
        str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_4).text),
        "Continuous"
    )

    test.compare(
        str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_3).text),
        "Blink"
    )

    test.compare(
        str(waitForObjectExists(names.wdRadioButtons_lbText_QLabel_2).text),
        "OFF"
    )

    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_3))

    previous_value = str(
        waitForObjectExists(names.frBody_lbValue_QLabel_5).text
    )

    for i in range(2):

        clickButton(
            waitForObject(names.aimingBeamSettingsWidget_btIncrease_WdPushButton)
        )

        current_value = str(
            waitForObjectExists(names.frBody_lbValue_QLabel_5).text
        )

        previous_intensity = float(previous_value.split("/")[0])
        current_intensity = float(current_value.split("/")[0])

        test.verify(
            current_intensity > previous_intensity,
            "Intensity increased after clicking + button"
        )

        previous_value = current_value

    for i in range(2):

        previous_value = str(
            waitForObjectExists(names.frBody_lbValue_QLabel_5).text
        )

        clickButton(
            waitForObject(names.aimingBeamSettingsWidget_btDecrease_WdPushButton)
        )

        current_value = str(
            waitForObjectExists(names.frBody_lbValue_QLabel_5).text
        )

        previous_intensity = float(previous_value.split("/")[0])
        current_intensity = float(current_value.split("/")[0])

        test.verify(
            current_intensity < previous_intensity,
            "Intensity decreased after clicking - button"
        )

    mouseClick(waitForObject(names.wdRadioButtons_lbText_QLabel_3))


def main():
    test.log("This TC Contains the SVV tag from GUI-ABD-001 to GUI-ABD-004")
    select_wired_footswitch()
    verify_aiming_beam_defaults()
    clickButton(waitForObject(names.wdRadioButtons_OFF_WdToolButton_2))
    
    
    
    