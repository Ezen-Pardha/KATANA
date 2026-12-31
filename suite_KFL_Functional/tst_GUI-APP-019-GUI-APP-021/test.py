
# -*- coding: utf-8 -*-

import names


def verify_text(object_name, expected_text, description):
    obj = waitForObjectExists(object_name)
    actual = str(obj.text)
    test.compare(actual, expected_text, description)


def main():

  

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel),
        20, 29, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    snooze(1)



    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_2),
        59, 6, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)



    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdLabel_4),
        197, 84, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_2),
        126, 41, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_h_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_y_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_c_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        114, 25, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

  

    mouseClick(
        waitForObject(names.frLeftButtons_lbIcon_WdIcon_5),
        66, 43, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_5),
        200, 19, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdLabel_10),
        49, 88, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)



    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_4),
        66, 38, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_5),
        36, 9, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_5, 89412),
        209, 28, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)


    mouseClick(
        waitForObject(names.summaryPresetScreen_lbText_QLabel),
        216, 59, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(waitForObject(names.keyboardPopup_k_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_d_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_y_KeyButton))

    mouseClick(
        waitForObject(names.keyboardPopup_lbIcon_WdIcon),
        38, 33, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

 

    mouseClick(
        waitForObject(names.frRightButtons_wdBottom_QWidget_7),
        142, 47, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_8),
        104, 61, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon_14),
        116, 40, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_11),
        232, 37, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_10),
        88, 35, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    

    verify_text(
        names.wdTitleBar_text_QLabel_8,
        "1/3 - Left Pedal",
        "Left Pedal screen is displayed"
    )

    verify_text(
        names.wdTitleBar_text_QLabel_9,
        'Edit preset "kidney"',
        "Edit Preset screen displayed"
    )

    mouseClick(
        waitForObject(names.wdTitleBar_text_QLabel_8),
        119, 10, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.presetPedalScreen_PresetSquareModeWidget),
        223, 347, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    verify_text(
        names.frRightButtons_lbText_QLabel_8,
        "Next",
        "Next button is displayed on Left Pedal screen"
    )


    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_8),
        221, 4, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    verify_text(
        names.wdTitleBar_text_QLabel_8,
        "2/3 - Right Pedal",
        "Right Pedal screen is displayed"
    )

    verify_text(
        names.frRightButtons_lbText_QLabel_8,
        "Next",
        "Next button is displayed on Right Pedal screen"
    )


    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_5),
        185, 34, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)


    mouseClick(
        waitForObject(names.summaryPresetScreen_lbText_QLabel),
        164, 37, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.keyboardPopup_y_KeyButton)
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbIcon_WdIcon),
        95, 39, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    verify_text(
        names.summaryPresetScreen_text_QLabel,
        "Left Pedal",
        "Left Pedal summary is displayed"
    )

    verify_text(
        names.summaryPresetScreen_lbFreq_QLabel,
        "Frequency",
        "Left Pedal Frequency label"
    )

    verify_text(
        names.summaryPresetScreen_lbFreqValue_QLabel,
        "20",
        "Left Pedal Frequency value is 20"
    )

    verify_text(
        names.summaryPresetScreen_lbPulseEnergy_QLabel,
        "Pulse Energy",
        "Left Pedal Pulse Energy label"
    )

    verify_text(
        names.summaryPresetScreen_lbEnergyValue_QLabel,
        "0.1",
        "Left Pedal Pulse Energy value is 0.1"
    )

    verify_text(
        names.summaryPresetScreen_lbPower_QLabel,
        "Power",
        "Left Pedal Power label"
    )

    verify_text(
        names.summaryPresetScreen_lbPowerValue_QLabel,
        "2",
        "Left Pedal Power value is 2"
    )

    verify_text(
        names.summaryPresetScreen_lbPulseMode_QLabel,
        "Standard",
        "Left Pedal Pulse Mode is Standard"
    )

 

    verify_text(
        names.summaryPresetScreen_text_QLabel_2,
        "Right Pedal",
        "Right Pedal summary is displayed"
    )

    verify_text(
        names.summaryPresetScreen_lbFreq_QLabel_2,
        "Frequency",
        "Right Pedal Frequency label"
    )

    verify_text(
        names.summaryPresetScreen_lbFreqValue_QLabel_2,
        "20",
        "Right Pedal Frequency value is 20"
    )

    verify_text(
        names.summaryPresetScreen_lbPulseEnergy_QLabel_2,
        "Pulse Energy",
        "Right Pedal Pulse Energy label"
    )

    verify_text(
        names.summaryPresetScreen_lbEnergyValue_QLabel_2,
        "0.1",
        "Right Pedal Pulse Energy value is 0.1"
    )

    verify_text(
        names.summaryPresetScreen_lbPulseMode_QLabel_2,
        "Standard",
        "Right Pedal Pulse Mode is Standard"
    )

    verify_text(
        names.summaryPresetScreen_lbPower_QLabel_2,
        "Power",
        "Right Pedal Power label"
    )

    verify_text(
        names.summaryPresetScreen_lbPowerValue_QLabel_2,
        "2",
        "Right Pedal Power value is 2"
    )


    mouseClick(
        waitForObject(names.summaryPresetScreen_wdParameters_QWidget),
        43, 8, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.summaryPresetScreen_wdParameters_QWidget_2),
        128, 25, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_6),
        181, 22, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

 

    verify_text(
        names.wdScrollArea_text_QLabel_11,
        "kidneyy",
        "Modified user preset name is displayed after saving"
    )


    mouseClick(
        waitForObject(names.frLeftButtons_wdBottom_QWidget_2),
        134, 46, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.frLeftButtons_wdBottom_QWidget_3),
        134, 46, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdLabel_4),
        268, 88, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_14),
        22, 21, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_11),
        113, 41, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_4),
        289, 64, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(
            names.wdCentral_div_style_line_height_130_Do_you_want_to_delete_the_selected_physicians_div_QLabel
        ),
        104, 70, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(
            names.wdCentral_div_style_line_height_130_Do_you_want_to_delete_the_selected_physicians_div_QLabel
        ),
        104, 15, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_text_QLabel_5),
        102, 22, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_4),
        477, 64, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon_15),
        115, 34, Qt.NoModifier, Qt.LeftButton
    )
