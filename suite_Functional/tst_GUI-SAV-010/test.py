
# -*- coding: utf-8 -*-

import names


def main():


    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon),
        72, 39, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    sendEvent(
        "QWheelEvent",
        waitForObject(names.homeScreen_lbIcon_WdIcon_5),
        533, 68, 120, 0, 2
    )

    test.compare(
        str(waitForObjectExists(
            names.homeScreen_lbText_QLabel_3
        ).text),
        "Manual",
        "PASS: Manual option is displayed on Home screen"
    )

    mouseClick(
        waitForObject(names.homeScreen_lbText_QLabel_3),
        345, 10, Qt.NoModifier, Qt.LeftButton
    )

 

    test.compare(
        str(waitForObjectExists(
            names.treatmentScreen_Back_WdToolButton
        ).text),
        "Back",
        "PASS: Program proceeds to Treatment screen"
    )

   

    sendEvent(
        "QWheelEvent",
        waitForObject(names.treatmentScreen_wdToolBar_QWidget),
        868, 4, -120, 0, 2
    )

    sendEvent(
        "QWheelEvent",
        waitForObject(names.treatmentScreen_wdToolBar_QWidget),
        868, 4, 120, 0, 2
    )

    clickButton(
        waitForObject(
            names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton,
            72585
        )
    )

    clickButton(
        waitForObject(
            names.wdFrequencyPickerWheel_btIncrease_WdPushButton
        )
    )

    clickButton(
        waitForObject(
            names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2
        )
    )

    clickButton(
        waitForObject(
            names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2
        )
    )


    test.compare(
        str(waitForObjectExists(
            names.treatmentScreen_Save_WdToolButton
        ).text),
        "Save",
        "PASS: Save button is displayed after parameter adjustments"
    )


    mouseClick(
        waitForObject(names.treatmentScreen_lbIcon_WdIcon),
        106, 39, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.savePresetScreen_lbText_QLabel),
        273, 74, Qt.NoModifier, Qt.LeftButton
    )

 

    test.verify(
        waitForObjectExists(
            names.savePresetScreen_lbText_QLabel
        ).visible,
        "PASS: Program enters Save User Preset screen"
    )


    clickButton(
        waitForObject(names.keyboardPopup_l_KeyButton)
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        71, 33, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_7, 94402),
        144, 30, Qt.NoModifier, Qt.LeftButton
    )

    test.verify(
        waitForObjectExists(
            names.wdPopup_btAccept_WdToolButton_4
        ).visible,
        "PASS: Select treatment type popup is displayed"
    )

    
    test.compare(
        waitForObjectExists(
            names.wdPopup_btAccept_WdToolButton_4
        ).enabled,
        False,
        "PASS: OK button remains disabled until treatment type is selected"
    )
