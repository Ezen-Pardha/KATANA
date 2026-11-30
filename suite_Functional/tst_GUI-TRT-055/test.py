# -*- coding: utf-8 -*-

import names
from common import *

def verify_continuous_wave_mode():
    
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel))

    test.compare(waitForObjectExists(names.wdCentral_titleLabel_QLabel).enabled, True)
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "Continuous Wave")

    test.compare(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).enabled, True)
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), "descriptionLabel")
    test.compare(
        str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
        "Continuous laser emission for a slightly deeper effect, best suited for tissue vaporization or ablation. May result in more tissue discoloration than pulsed emission"
    )

    test.compare(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).enabled, True)
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), "lbHeaderRightText")
    test.compare(
        str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text),
        "Average power will be increased. Check settings prior to firing the laser."
    )
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.compare(str(waitForObjectExists(names.cWModeWidget_btPulseMode_PulseModeButton).objectName), "btPulseMode")
    test.compare(str(waitForObjectExists(names.cWModeWidget_btPulseMode_PulseModeButton).text), "Continuous Wave")

    clickButton(waitForObject(names.wdPowerPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPowerPickerWheel_btIncrease_WdPushButton))

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel))

    test.compare(waitForObjectExists(names.wdCentral_titleLabel_QLabel).enabled, True)
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "Continuous Wave")

    test.compare(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).enabled, True)
    test.compare(
        str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
        "Continuous laser emission for a slightly deeper effect, best suited for tissue vaporization or ablation. May result in more tissue discoloration than pulsed emission"
    )

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))

    clickButton(waitForObject(names.wdPowerPickerWheel_btIncrease_WdPushButton_2))
    clickButton(waitForObject(names.wdPowerPickerWheel_btIncrease_WdPushButton_2))

    test.passes("Continuous Wave mode details and Power controls verified successfully.")

def main():
    test.log( "This TC contains the SVV tag from GUI-TRT-055 to GUI-TRT-056.")
    select_wired_footswitch()
    navigate_soft_tissue_to_ablate()
    verify_continuous_wave_mode()
    test.passes("CW mode was Verified Successfully")
    
