
# -*- coding: utf-8 -*-

import names


def verify_text(object_name, expected, description):
    actual = str(waitForObjectExists(object_name).text)

    test.compare(
        actual,
        expected,
        description
    )


def verify_mode_popup():

    modes = [
        (names.wdCentral_lbText_QLabel_4, "Standard"),
        (names.wdCentral_lbText_QLabel, "MRP"),
        (names.wdCentral_lbText_QLabel_5, "Fine Particle"),
        (names.wdCentral_lbText_QLabel_2, "Large Particle"),
        (names.wdPopup_lbText_QLabel_14, "Continuous Wave"),
        (names.wdPopup_lbText_QLabel_8, "Tissue Cut"),
        (names.wdCentral_lbText_QLabel_6, "Tissue Ablate")
    ]

    for object_name, expected_mode in modes:
        verify_text(
            object_name,
            expected_mode,
            "Available Pulse Mode validation: {}".format(
                expected_mode
            )
        )


def main():

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel),
        125, 5, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_3),
        24, 38, Qt.NoModifier, Qt.LeftButton
    )

    sendEvent(
        "QMouseEvent",
        waitForObject(names.settingsScreen_wdToolBar_WdToolBar),
        QEvent.MouseButtonDblClick,
        1099, 69, Qt.LeftButton, 1, 0
    )

    sendEvent(
        "QMouseEvent",
        waitForObject(names.settingsScreen_wdToolBar_WdToolBar),
        QEvent.MouseButtonRelease,
        1099, 69, Qt.LeftButton, 0, 0
    )

    sendEvent(
        "QWheelEvent",
        waitForObject(names.o_ScreenSwitcher),
        1342, 161, 120, 0, 2
    )

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdLabel_2),
        231, 87, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frLeftButtons_lbIcon_WdIcon_14),
        148, 41, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_6),
        192, 34, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_2),
        53, 40, Qt.NoModifier, Qt.LeftButton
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
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        711, 72, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        981, 59, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        32, 5, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frLeftButtons_lbText_QLabel_3),
        61, 8, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_5),
        49, 27, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdLabel_13),
        118, 27, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_wdBottom_QWidget_6),
        75, 46, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_5),
        201, 25, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_5),
        201, 25, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.summaryPresetScreen_lbText_QLabel),
        209, 38, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_P_KeyButton))

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        122, 12, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.summaryPresetScreen_lbText_QLabel),
        143, 69, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        535, 76, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        980, 62, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        32, 5, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_6),
        167, 15, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_wdBottom_QWidget),
        147, 91, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_8),
        775, 67, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel_17),
        64, 1, Qt.NoModifier, Qt.LeftButton
    )


    verify_text(
        names.wdScrollArea_text_QLabel_11,
        "Preset",
        "Add/Edit Presets screen validation"
    )

    preset_name = str(
        waitForObjectExists(
            names.wdScrollArea_text_QLabel_11
        ).text
    )

    test.compare(
        preset_name,
        "Preset",
        "Preset"
    )

    mouseClick(
        waitForObject(names.wdScrollArea_lbIcon_QLabel_7),
        59, 58, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.frRightButtons_lbText_QLabel_10,
        "Edit",
        "Edit button validation"
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_10),
        86, 2, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdTitleBar_text_QLabel_8,
        "1/3 - Left Pedal",
        "Left Pedal Edit Preset screen validation"
    )

    verify_text(
        names.presetPedalScreen_lbText_QLabel_2,
        "Standard",
        "Left Pedal default pulse mode validation"
    )



    mouseClick(
        waitForObject(names.presetPedalScreen_lbIcon_WdIcon),
        60, 48, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdPopup_lbText_QLabel_16,
        "Cancel",
        "Left Pedal Pulse Mode Cancel button validation"
    )

 

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_3),
        627, 70, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.presetPedalScreen_lbText_QLabel_2,
        "Standard",
        "Left Pedal mode remains unchanged after Cancel"
    )



    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_2),
        110, 34, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_3),
        82, 29, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_4),
        71, 50, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_5),
        76, 38, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_6),
        69, 57, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon_6),
        106, 56, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_7),
        71, 50, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_3),
        576, 48, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_3),
        175, 70, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_2),
        83, 26, Qt.NoModifier, Qt.LeftButton
    )

    verify_mode_popup()



    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_3),
        618, 91, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdPopup_lbText_QLabel_15,
        "OK",
        "Left Pedal Pulse Mode OK button validation"
    )

    mouseClick(
        waitForObject(names.wdPopup_wdBottom_QWidget_6),
        91, 42, Qt.NoModifier, Qt.LeftButton
    )



    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_8),
        209, 3, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdTitleBar_text_QLabel_8,
        "2/3 - Right Pedal",
        "Right Pedal Edit Preset screen validation"
    )

    mouseClick(
        waitForObject(names.presetPedalScreen_lbIcon_WdIcon),
        82, 47, Qt.NoModifier, Qt.LeftButton
    )



    verify_mode_popup()


    mouseClick(
        waitForObject(names.wdCentral_lbText_QLabel_4),
        72, 7, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_3),
        106, 43, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdCentral_lbText_QLabel_4,
        "Standard",
        "Right Pedal Standard mode selection"
    )

    mouseClick(
        waitForObject(names.wdCentral_wdBottom_QWidget_3),
        119, 64, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdCentral_lbText_QLabel,
        "MRP",
        "Right Pedal MRP mode selection"
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_4),
        129, 53, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdCentral_lbText_QLabel_5,
        "Fine Particle",
        "Right Pedal Fine Particle mode selection"
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_5),
        83, 51, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdCentral_lbText_QLabel_2,
        "Large Particle",
        "Right Pedal Large Particle mode selection"
    )

    mouseClick(
        waitForObject(names.wdCentral_lbIcon_WdIcon_7),
        64, 52, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdPopup_lbText_QLabel_14,
        "Continuous Wave",
        "Right Pedal Continuous Wave mode selection"
    )

    mouseClick(
        waitForObject(names.wdPopup_wdBottom_QWidget_5),
        99, 65, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdPopup_lbText_QLabel_8,
        "Tissue Cut",
        "Right Pedal Tissue Cut mode selection"
    )

    mouseClick(
        waitForObject(names.wdCentral_lbText_QLabel_6),
        126, 3, Qt.NoModifier, Qt.LeftButton
    )

    verify_text(
        names.wdCentral_lbText_QLabel_6,
        "Tissue Ablate",
        "Right Pedal Tissue Ablate mode selection"
    )

    mouseClick(
        waitForObject(names.wdCentral_lbText_QLabel_4),
        91, 4, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_3),
        380, 52, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel_15),
        89, 2, Qt.NoModifier, Qt.LeftButton
    )

  

    mouseClick(
        waitForObject(names.presetPedalScreen_wdToolBar_WdToolBar),
        843, 112, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_5),
        65, 44, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.summaryPresetScreen_wdToolBar_WdToolBar),
        805, 72, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_9, 37233),
        139, 10, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_11),
        298, 28, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frLeftButtons_lbIcon_WdIcon_4),
        153, 40, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frLeftButtons_lbText_QLabel_13),
        139, 0, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_6),
        232, 37, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_14),
        50, 28, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_11),
        107, 32, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_4),
        489, 28, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_4),
        768, 65, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel_19),
        25, 0, Qt.NoModifier, Qt.LeftButton
    )
