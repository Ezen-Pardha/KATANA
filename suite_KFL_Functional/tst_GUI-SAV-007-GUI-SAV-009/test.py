# -*- coding: utf-8 -*-

import names


def wait_short():
    snooze(1)


def wait_screen():
    snooze(2)


def wait_popup():
    snooze(2)


def verify_modified_preset():

    wait_screen()

    actual_text = str(
        waitForObjectExists(
            names.wdTitleBar_text_QLabel_20
        ).text
    )

    test.compare(
        actual_text,
        "- Modified",
        "Modified preset title validation"
    )


def verify_save_button():

    actual_text = str(
        waitForObjectExists(
            names.treatmentScreen_Save_WdToolButton
        ).text
    )

    test.compare(
        actual_text,
        "Save",
        "Save button text validation"
    )


def verify_treatment_type_popup(expected_category):

    wait_popup()

    message = (
        "Program provides 'Select treatment type' popup, "
        "Program pre-selects " + expected_category
    )
    

    popup_found = test.ocrTextPresent(
        "Select treatment type",
        {"message": message}
    )

    if not popup_found:

        test.log(
            "Expected failure: Select treatment type popup "
            "is not available for " + expected_category
        )

        return False

    test.passes(
        "Select treatment type popup is present for "
        + expected_category
    )

    category_found = test.ocrTextPresent(
        expected_category,
        {
            "message":
            "Verify preselected category: " + expected_category
        }
    )

    if category_found:
        test.passes(
            "Verified preselected category: " + expected_category
        )

    return category_found


def test_lithotripsy():

    test.log("Starting Lithotripsy Preset Validation")

    mouseClick(
        waitForObject(names.homeScreen_lbIcon_WdIcon),
        181, 74,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
        240, 76,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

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

    wait_screen()

    verify_modified_preset()
    verify_save_button()

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel),
        96, 5,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.savePresetScreen_lbText_QLabel),
        174, 36,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_popup()

    clickButton(
        waitForObject(names.keyboardPopup_d_KeyButton)
    )

    mouseClick(
        waitForObject(names.keyboardPopup_wdFooter_QWidget),
        541, 75,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        36, 1,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_6),
        138, 11,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel_2, 51901),
        135, 2,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    verify_treatment_type_popup("Lithotripsy")




def test_soft_tissue():

    test.log("Starting Soft Tissue Preset Validation")

    mouseClick(
        waitForObject(names.homeScreen_lbIcon_WdIcon_2),
        205, 91,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
        210, 48,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    clickButton(
        waitForObject(
            names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton
        )
    )

    clickButton(
        waitForObject(
            names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2
        )
    )

    clickButton(
        waitForObject(
            names.wdFrequencyPickerWheel_btIncrease_WdPushButton
        )
    )

    clickButton(
        waitForObject(
            names.wdFrequencyPickerWheel_btIncrease_WdPushButton_2
        )
    )

    snooze(3)

    verify_modified_preset()

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel),
        155, 7,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_6),
        97, 22,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel_2),
        67, 1,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    verify_treatment_type_popup("Soft Tissue")



def test_bph():

    test.log("Starting BPH Preset Validation")

    mouseClick(
        waitForObject(names.homeScreen_lbIcon_WdIcon_3),
        196, 89,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
        212, 53,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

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

    wait_screen()

    verify_modified_preset()

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel),
        121, 5,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.savePresetScreen_presetNameWidget_QWidget),
        467, 129,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.savePresetScreen_lbText_QLabel),
        208, 63,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_popup()

    clickButton(
        waitForObject(names.keyboardPopup_h_KeyButton)
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        95, 13,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_7),
        237, 31,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel),
        100, 19,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.savePresetScreen_lbText_QLabel),
        240, 39,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_popup()

    clickButton(
        waitForObject(names.keyboardPopup_h_KeyButton)
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        151, 4,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_7),
        200, 34,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel_25),
        108, 27,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_popup()

    clickButton(
        waitForObject(names.keyboardPopup_btBackspace_WdPushButton)
    )

    mouseClick(
        waitForObject(names.keyboardPopup_lbText_QLabel),
        96, 1,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_7),
        174, 24,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.treatmentScreen_lbText_QLabel_2),
        53, 33,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    verify_treatment_type_popup("BPH")

def test_delete_preset():

 

    mouseClick(
        waitForObject(names.homeScreen_lbIcon_WdIcon_4),
        363, 54,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_7),
        81, 7,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_15),
        109, 12,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.wdScrollArea_lbText_WdLabel_7),
        271, 86,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_10),
        40, 24,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_lbIcon_QLabel_4),
        52, 3,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_9),
        241, 27,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_9),
        58, 19,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_popup()

    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon_7),
        92, 35,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_popup()

    mouseClick(
        waitForObject(names.frLeftButtons_lbText_QLabel_23),
        55, 26,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_screen()

def main():



    
    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel),
        162, 19,
        Qt.NoModifier,
        Qt.LeftButton
    )

    wait_popup()

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    wait_screen()

   
    test_lithotripsy()

   
    test_soft_tissue()

    
    test_bph()

    
    test_delete_preset()

  
    
