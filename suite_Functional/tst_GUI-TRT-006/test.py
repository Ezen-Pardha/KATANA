# -*- coding: utf-8 -*-

import names
from common import *
def verify_pulse_modes():
    test.compare(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).enabled, True)
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).objectName), 
                 "lbText")
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text), 
                 "Fine Particle")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
                  "MRP")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
                  "Two part pulse intended to reduce stone retropulsion")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
 

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon))
    
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), 
                 "MRP")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), 
                 "Two part pulse intended to reduce stone retropulsion")

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    test.imagePresent("mrp_left")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_2))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
                  "Large Particle")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), 
                 "A multi-part pulse intended to maximize stone fragmentation")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), 
                 "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), 
                 "Average power will be decreased. Check settings prior to firing the laser.\nCurrent Peak Power is unsupported. Peak Power will increase.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))

    test.imagePresent("default_right")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), "MRP")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), "Two part pulse intended to reduce stone retropulsion")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), "Average power will be decreased. Check settings prior to firing the laser.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.imagePresent("mrp_right")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_3))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text), 
                 "Fine Particle")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
                  "A multi-part pulse intended to maximize stone ablation rates")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), 
                 "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text),
                  "Average power will be increased. Check settings prior to firing the laser.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    test.imagePresent("fineparticle_right")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_3))
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_2))

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).objectName), 
                 "titleLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
                  "Large Particle")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).objectName), 
                 "descriptionLabel")
    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text), 
                 "A multi-part pulse intended to maximize stone fragmentation")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).objectName), 
                 "lbHeaderRightText")
    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text), 
                 "Average power will be decreased. Check settings prior to firing the laser.")



def main():
    test.log("This TC contains SVV tags from GUI-TRT-006")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pulse_modes()
    test.passes("GUI-TRT-006 was verified with all pulse modes")


