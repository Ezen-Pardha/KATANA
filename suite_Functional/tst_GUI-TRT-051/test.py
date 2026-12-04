# -*- coding: utf-8 -*-

import names
from common import *

def average_power_caution_verifaction():
    for _ in range(13):
        clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
        snooze(0.5)
    test.compare(str(waitForObjectExists(names.treatmentScreen_text_QLabel).objectName), "text")
    test.compare(str(waitForObjectExists(names.treatmentScreen_text_QLabel).text), "Ureteral Stone")
    test.passes("Pulse Energy controls and Ureteral Stone text verified successfully.")
    test.imagePresent("ValueCaution") 
    for _ in range(8):
        clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2))
        snooze(0.5)
   
    test.imagePresent("Caution_Right")
    snooze(.5)
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton))
    snooze(.5)
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btDecrease_WdPushButton_2))
    snooze(0.5)
    test.imagePresent("No_Caution_Right")
   

def main():
   test.log( "This TC contains the SVV tag from GUI-TRT-051 to GUI-TRT-054.")
   select_wired_footswitch()
   navigate_lithotripsy_to_ureteral_stone()
   average_power_caution_verifaction()
   test.passes("GUI-TRT-051 to GUI-TRT-054 verified Successfully")
   
