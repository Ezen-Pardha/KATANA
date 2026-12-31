# -*- coding: utf-8 -*-

import names
from common import *
def main():
    test.log("This TC contains SVV tags from GUI-TRT-004")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()

    test.imagePresent("peakpower_1")
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel))
    test.imagePresent("peakpower_2")
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel))
    test.imagePresent("peakpower_3")
    test.passes("GUI-TRT-004 was verified")

