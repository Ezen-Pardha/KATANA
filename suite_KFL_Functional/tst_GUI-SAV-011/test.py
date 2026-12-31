
# -*- coding: utf-8 -*-

import names


def main():

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 161, 17, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    test.compare(
        waitForObjectExists(names.homeScreen_lbIcon_WdIcon).enabled,
        True,
        "PASS: Home screen is displayed"
    )

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon), 278, 95, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel), 317, 74, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2))

    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_20).text),
        "- Modified",
        "PASS: Modified suffix is displayed after parameter adjustments"
    )

    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel), 97, 16, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.savePresetScreen_lbText_QLabel), 268, 51, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.keyboardPopup_d_KeyButton))

    mouseClick(waitForObject(names.keyboardPopup_wdFooter_QWidget), 593, 97, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.keyboardPopup_wdFooter_QWidget), 983, 59, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 163, 6, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.savePresetScreen_wdToolBar_WdToolBar), 839, 76, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 48, 36, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4), 97, 18, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 219, 99, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.wdScrollArea_item_0_WdPhysicianViewItem))

    test.compare(
        waitForObjectExists(names.wdGridView_lbIcon_QLabel).enabled,
        True,
        "Saved preset icon is enabled"
    )

    mouseClick(waitForObject(names.wdGridView_text_QLabel), 156, 0, Qt.NoModifier, Qt.LeftButton)

    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel).text),
        "Renal Stoned",
        "Renal Stoned displayed"
    )

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4), 85, 32, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 66, 12, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_2), 151, 84, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 130, 37, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_7), 214, 30, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_9), 95, 43, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_wdFooter_QWidget_2), 454, 84, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_wdFooter_QWidget_2), 772, 50, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_10), 42, 6, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_23), 113, 2, Qt.NoModifier, Qt.LeftButton)
