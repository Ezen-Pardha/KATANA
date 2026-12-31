# -*- coding: utf-8 -*-

import names
from common import *

def main():
    test.log("SVV TAG:POP-GEN-001, POP-GEN-002, POP-GEN-003, POP-GEN-005 ")
    test.log("SVV TAG:POP-GEN-001 Popup Frame Title")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon, 96360), 167, 38, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.footswitchPopup_lbTitle_QLabel).text), "Select Footswitch")
    actual_title = str(waitForObjectExists(names.footswitchPopup_lbTitle_QLabel).text)
    
    if actual_title == "Select Footswitch":
        test.passes("Wireless Pairing Confirmation popup title is displayed successfully.")
    else:
        test.fail("Wireless Pairing Confirmation popup title verification failed. Actual title: " + actual_title)
        
    test.log("SVV TAG: POP-GEN-002 Popup Frame Title Icon")
    
    icon = waitForObjectExists(names.footswitchPopup_lbIcon_QLabel)
    
    if icon.visible:
        test.passes("Wireless Pairing Confirmation popup title icon is displayed.")
    else:
        test.fail("Wireless Pairing Confirmation popup title icon is not displayed.")
    test.log("SVV TAG: POP-GEN-003 Popup Frame Main Text")    
    actual_title = str(waitForObjectExists(names.footswitchPopup_lbTitle_QLabel).text)
    if actual_title == "Select Footswitch":
        test.passes("Select Footswitch popup title verification passed.")
    else:
        test.fail("Select Footswitch popup title verification failed. Actual title: " + actual_title)
    
    test.log("SVV TAG: POP-GEN-005 Popup Frame Page Navigation Buttons")  

    wired_button = str(waitForObjectExists(names.footswitchPopup_pbWired_WdPushButton).text)
    wireless_button = str(waitForObjectExists(names.footswitchPopup_pbWireless_WdPushButton).text)
    
    if wired_button == "Wired" and wireless_button == "Wireless":
        test.passes("Footswitch selection popup displays Wired and Wireless buttons successfully.")
    else:
        test.fail("Footswitch selection button verification failed. Wired: " + wired_button + ", Wireless: " + wireless_button)
 



        
   
    
    
