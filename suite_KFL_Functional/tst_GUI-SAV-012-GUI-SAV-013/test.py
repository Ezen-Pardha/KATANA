
# -*- coding: utf-8 -*-

import names

def verify_text(object_name, expected_text, description):

    obj = waitForObjectExists(object_name)
    actual_text = str(obj.text)

    test.compare(
        actual_text,
        expected_text,
        "{} | Expected: '{}' | Actual: '{}'".format(
            description, expected_text, actual_text
        )
    )


def verify_ocr_text(expected_text, description):

    result = test.ocrTextPresent(expected_text)

    test.verify(
        result,
        "{} | Expected OCR text: '{}'".format(
            description, expected_text
        )
    )


def main():


    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon),
        65, 8, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    mouseClick(
        waitForObject(names.homeScreen_HomeScreen),
        415, 352, Qt.NoModifier, Qt.LeftButton
    )


    verify_text(
        names.homeScreen_lbProcedure_QLabel,
        "Procedure Presets",
        "Procedure Presets screen validation"
    )

    mouseClick(
        waitForObject(names.homeScreen_lbIcon_WdIcon),
        233, 99, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
        80, 73, Qt.NoModifier, Qt.LeftButton
    )



    clickButton(
        waitForObject(
            names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton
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

 

    verify_ocr_text(
        "Lithotripsy > Renal Stone- Modified",
        "Modified treatment title validation"
    )

  

    verify_text(
        names.treatmentScreen_lbText_QLabel,
        "Save",
        "Save Preset button validation"
    )

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel),
        118, 23, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.savePresetScreen_lbText_QLabel),
        198, 71, Qt.NoModifier, Qt.LeftButton
    )



    clickButton(
        waitForObject(names.keyboardPopup_d_KeyButton)
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        475, 59, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdHeader_QWidget),
        31, 107, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.keyboardPopup_wdEdit_WdLineEdit,
        "Renal Stoned",
        "Preset name entry validation"
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        664, 70, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbIcon_WdIcon),
        119, 41, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.savePresetScreen_wdToolBar_WdToolBar),
        734, 71, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_7),
        146, 44, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.treatmentScreen_lbIcon_WdIcon_4),
        138, 22, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_2),
        68, 10, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_5),
        210, 27, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdLabel_20),
        207, 90, Qt.NoModifier, Qt.LeftButton
    )

  

    mouseClick(
        waitForObject(names.frLeftButtons_wdBottom_QWidget_2),
        140, 46, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_14), 80, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_32), 81, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 369, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 137, 84, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdGridView_text_QLabel).text), "Renal Stoned")
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_15), 99, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11), 204, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_9), 91, 40, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_7), 114, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 142, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_17), 142, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 65, 29, Qt.NoModifier, Qt.LeftButton)


