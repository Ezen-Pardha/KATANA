# -*- coding: utf-8 -*-
import names
from common import *

def main():
    test.log("This TC Contains The SVV tag from POP-PSM-006 to POP-PSM-008")
    select_wired_footswitch()

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5))
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3))
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "MRP")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), "Two part pulse intended to reduce stone retropulsion")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), "Average power will be maintained but pulse energy will be increased. Check settings prior to firing the laser.")
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Left: Select Mode")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10))
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text), "MRP")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdCentral_wdBottom_QWidget_2))
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "Large Particle")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), "A multi-part pulse intended to maximize stone fragmentation")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), "Average power will be increased. Check settings prior to firing the laser.")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_11))
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_3))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Right: Select Mode")
    clickButton(waitForObject(names.wdCentral_Tissue_Cut_PulseModeButton))
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "Tissue Cut")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), "A multi-part pulse intended to aid in mechanical tissue separation and reduce charring of the tissue")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), "Average power will be increased. Check settings prior to firing the laser.")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10))
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_3).text), "Tissue Cut")
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_2))
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "Large Particle")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), "A multi-part pulse intended to maximize stone fragmentation")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_16))
    test.passes("Pulse Mode Button Checked")
