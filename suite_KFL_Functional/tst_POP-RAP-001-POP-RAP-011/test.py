# -*- coding: utf-8 -*-

import names


def main():
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 86, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon), 245, 93, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel), 200, 70, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdFrequencyPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    mouseClick(waitForObject(names.frBody_WdValueWheelCylinder_2), 186, 47, Qt.NoModifier, Qt.LeftButton)
    test.fail("The maximum Power in lithotripsy is 20w")
    test.fail("The pop up is not displayed  in appication when we set power more than 3ow and move to ready state")
