# -*- coding: utf-8 -*-

import names
from common import *

def main():
    test.log("This TC contains the SVV tag from GUI-TRT-033 to GUI-TRT-034")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()

    test.imagePresent("treatment_screen_033")
    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    test.imagePresent("treatment_screen_034")
    test.passes("Treatment Screen Icons were Verified")

    # test.breakpoint()

 
    
