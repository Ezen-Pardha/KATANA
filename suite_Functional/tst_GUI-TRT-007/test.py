# -*- coding: utf-8 -*-

import names
from common import *
def verify_continuous_wave_mode():
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "Continuous Wave")

    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), "Continuous laser emission for a slightly deeper effect, best suited for tissue vaporization or ablation. May result in more tissue discoloration than pulsed emission")

    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), "Average power will be increased. Check settings prior to firing the laser.")

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    test.imagePresent("left_cw")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon))

    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), "Continuous laser emission for a slightly deeper effect, best suited for tissue vaporization or ablation. May result in more tissue discoloration than pulsed emission")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.imagePresent("cw_right")

def verify_pulse_modes():

    mouseClick(waitForObject(names.cWModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_2))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName),
                  "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
                  "Standard")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName),
                  "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), 
                 "Standard pulsed (square-shaped) laser emission")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), 
                 "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), 
                 "Average power will be decreased. Check settings prior to firing the laser.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_8))
    test.imagePresent("standard_left")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName),
                  "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), 
                 "Tissue Cut")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
                  "A multi-part pulse intended to aid in mechanical tissue separation and reduce charring of the tissue")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), 
                 "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), 
                 "Average power will be maintained but pulse energy will be increased. Check settings prior to firing the laser.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.imagePresent("Tissue_cut_left")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_2))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), 
                 "Tissue Ablate")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), 
                 "A multi-part pulse intended to precisely vaporize tissue")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), 
                 "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), 
                 "Average power will be maintained but pulse energy will be increased. Check settings prior to firing the laser.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.imagePresent("Tissue_Ablate_left")

    mouseClick(waitForObject(names.cWModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), 
                 "Tissue Cut")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName),
                  "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), 
                 "A multi-part pulse intended to aid in mechanical tissue separation and reduce charring of the tissue")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.imagePresent("Tissue_cut_right")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_2))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), 
                 "Tissue Ablate")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), 
                 "A multi-part pulse intended to precisely vaporize tissue")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName),
                  "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), 
                 "Average power will be maintained but pulse energy will be increased. Check settings prior to firing the laser.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.imagePresent("Tissue_Ablate_right", {"occurrence": 2})
    test.fail("Large Particle pulse modes is not available")


def main():
    verify_cw_pulse_modes()

def main():
    test.log("This TC contains SVV tags from GUI-TRT-007")
    select_wired_footswitch()
    navigate_soft_tissue_to_ablate()
    verify_continuous_wave_mode()
    verify_pulse_modes()





