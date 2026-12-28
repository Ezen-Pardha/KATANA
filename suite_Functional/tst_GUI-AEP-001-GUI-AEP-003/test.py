
# -*- coding: utf-8 -*-

import names


def main():


    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel),
        78, 15, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_2),
        27, 22, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_6),
        167, 3, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_2),
        61, 28, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_P_KeyButton))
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
        680, 69, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        308, 67, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        973, 70, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdBottom_QWidget),
        60, 43, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.physicianEditScreen_text_QLabel),
        122, 21, Qt.NoModifier, Qt.LeftButton
    )


    physician_screen = str(
        waitForObjectExists(
            names.physicianEditScreen_text_QLabel
        ).text
    )

    test.compare(
        physician_screen,
        "Physician List",
        "Physician List screen validation"
    )

    default_physician = str(
        waitForObjectExists(
            names.wdScrollArea_text_QLabel_21
        ).text
    )

    test.log(
        "Physician List - Physician name displayed: {}".format(
            default_physician
        )
    )

    test.compare(
        default_physician,
        "Default",
        "Default physician name validation"
    )

    physician = str(
        waitForObjectExists(
            names.wdScrollArea_text_QLabel_14
        ).text
    )

    test.log(
        "Physician List - Physician name displayed: {}".format(
            physician
        )
    )

    test.compare(
        physician,
        "Physician",
        "Physician name validation"
    )

    test.compare(
        str(waitForObjectExists(
            names.frLeftButtons_lbText_QLabel_3
        ).text),
        "Cancel",
        "Cancel button validation"
    )


    mouseClick(
        waitForObject(names.physicianEditScreen_wdToolBar_WdToolBar),
        228, 85, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.physicianEditScreen_wdToolBar_WdToolBar),
        518, 72, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frLeftButtons_lbIcon_WdIcon_5),
        53, 41, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_6),
        79, 30, Qt.NoModifier, Qt.LeftButton
    )


    test.compare(
        str(waitForObjectExists(
            names.frRightButtons_lbText_QLabel_3
        ).text),
        "Add",
        "Add button validation"
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_2),
        90, 40, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_keyboard_QWidget),
        182, 214, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_keyboard_QWidget),
        1177, 155, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_controlButtons_QWidget),
        619, 121, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        567, 54, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        677, 92, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbIcon_WdIcon_2),
        79, 34, Qt.NoModifier, Qt.LeftButton
    )


    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_14),
        81, 36, Qt.NoModifier, Qt.LeftButton
    )

    test.compare(
        str(waitForObjectExists(
            names.frRightButtons_lbText_QLabel_16
        ).text),
        "Edit",
        "Edit button validation"
    )

    selected_physician = str(
        waitForObjectExists(
            names.wdScrollArea_text_QLabel_14
        ).text
    )

    test.log(
        "Selected physician for editing: {}".format(
            selected_physician
        )
    )

    test.compare(
        selected_physician,
        "Physician",
        "Selected physician name validation"
    )


    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_15),
        121, 39, Qt.NoModifier, Qt.LeftButton
    )

    edited_physician = str(
        waitForObjectExists(
            names.keyboardPopup_wdEdit_WdLineEdit
        ).text
    )

    test.log(
        "Edit keypad - Existing physician name displayed: {}".format(
            edited_physician
        )
    )

    test.compare(
        edited_physician,
        "Physician",
        "Edit keypad existing physician name validation"
    )


    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        582, 67, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel_2),
        56, 1, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_11),
        86, 29, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_4),
        434, 46, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_wdFooter_QWidget_4),
        498, 73, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel_19),
        39, 5, Qt.NoModifier, Qt.LeftButton
    )
