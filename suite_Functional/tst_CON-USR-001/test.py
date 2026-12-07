
import names
from common import *


def save_user_preset(preset_name, treatment_button, confirm_button,
                     keyboard_confirm_button, keyboard_mode="alphabet",
                     backspaces=12):


    snooze(1)
    mouseClick(waitForObject(treatment_button))
    snooze(1)

    mouseClick(waitForObject(names.savePresetScreen_lbText_QLabel))
    snooze(1)


    for i in range(backspaces):
        clickButton(
            waitForObject(names.keyboardPopup_btBackspace_WdPushButton)
        )
        snooze(1)

   
    for char in preset_name:
        required_mode = "numeric" if char.isdigit() else "alphabet"

        if keyboard_mode != required_mode:
            clickButton(
                waitForObject(
                    names.keyboardPopup_btNumbersAlphabet_WdPushButton
                )
            )
            snooze(1)
            keyboard_mode = required_mode

        key = getattr(names, "keyboardPopup_%s_KeyButton" % char)
        clickButton(waitForObject(key))
        snooze(1)

    mouseClick(waitForObject(keyboard_confirm_button))
    snooze(1)

    mouseClick(waitForObject(confirm_button))
    snooze(1)

    return keyboard_mode


def verify_user_preset_selection():

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_3), 124, 8,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 238, 20,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_9), 135, 7,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_2), 94, 3,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 336, 1,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 108, 13,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 53, 20,
               Qt.NoModifier, Qt.LeftButton)


    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_7), 48, 36,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3), 59, 28,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_6), 31, 30,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_2), 44, 45,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_4), 38, 35,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_5), 31, 27,
               Qt.NoModifier, Qt.LeftButton)

    clickButton(
        waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2)
    )
    clickButton(
        waitForObject(names.wdScrollArea_wdPresetViewItem_0_WdPresetViewItem)
    )

 
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3), 54, 10,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_6), 57, 47,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_2), 14, 26,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_4), 19, 28,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_5), 40, 11,
               Qt.NoModifier, Qt.LeftButton)

    clickButton(
        waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2)
    )

    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_7), 52, 30,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_3), 36, 24,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_6), 25, 17,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_2), 55, 35,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_4), 25, 35,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_5), 23, 6,
               Qt.NoModifier, Qt.LeftButton)

    clickButton(
        waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2)
    )


    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_7), 34, 42,
               Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_2), 39, 33,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_9), 116, 16,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_10), 73, 8,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 136, 40,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 140, 16,
               Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_4), 108, 0,
               Qt.NoModifier, Qt.LeftButton)


def main():

    test.log("This TC contains SVV tags from CON-USR-001")

    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()

    keyboard_mode = "alphabet"

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test1",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbText_QLabel_6,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=12
    )



    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test2",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbText_QLabel_6,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=12
    )



    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test3",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=12
    )



    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test4",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=12
    )

  

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test5",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbText_QLabel_6,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=12
    )


    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test6",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbText_QLabel_6,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=12
    )

    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_2))
    snooze(1)

    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon))
    snooze(1)

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    snooze(1)

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    )
    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test7",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=11
    )


    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btDecrease_WdPushButton)
    )
    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btDecrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test8",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=11
    )



    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btDecrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test9",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbIcon_WdIcon,
        keyboard_mode,
        backspaces=11
    )



    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test10",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbIcon_WdIcon,
        keyboard_mode,
        backspaces=11
    )



    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    snooze(1)

    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_2))
    snooze(1)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    snooze(1)

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test11",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=11
    )


    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test12",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbIcon_WdIcon,
        keyboard_mode,
        backspaces=11
    )


    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test13",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=11
    )



    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    snooze(1)

    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3))
    snooze(1)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    snooze(1)

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test14",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbIcon_WdIcon,
        keyboard_mode,
        backspaces=10
    )

    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test15",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbIcon_WdIcon,
        keyboard_mode,
        backspaces=9
    )


    mouseClick(waitForObject(names.pulseModeWidget_wdPulseModeLayout_QWidget))
    snooze(1)

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    snooze(1)

    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3))
    snooze(1)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    snooze(1)

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test16",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=11
    )


    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btDecrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test17",
        names.treatmentScreen_lbText_QLabel,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=11
    )


    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btDecrease_WdPushButton_2)
    )

    keyboard_mode = save_user_preset(
        "test18",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=13
    )



    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btDecrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test19",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbIcon_WdIcon,
        keyboard_mode,
        backspaces=13
    )


    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    snooze(1)

    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_2))
    snooze(1)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    snooze(1)

    clickButton(
        waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test20",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbText_QLabel,
        keyboard_mode,
        backspaces=11
    )


    clickButton(
        waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton)
    )

    keyboard_mode = save_user_preset(
        "test21",
        names.treatmentScreen_lbIcon_WdIcon,
        names.frRightButtons_lbIcon_WdIcon_7,
        names.keyboardPopup_lbIcon_WdIcon,
        keyboard_mode,
        backspaces=11
    )
    test.passes("Created 20 presets Successfully")



