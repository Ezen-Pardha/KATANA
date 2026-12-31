# -*- coding: utf-8 -*-

import names
from common import *
def main():
    test.log("This TC contains SVV tags from GUI-TRT-005")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()

    test.imagePresent("peakpower_1")
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel), 58, 75, Qt.NoModifier, Qt.LeftButton)
    test.imagePresent("peakpower_2")
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel), 42, 64, Qt.NoModifier, Qt.LeftButton)
    test.imagePresent("peakpower_3")

    test.imagePresent("peakpower 4")
    test.passes("GUI-TRT-005 was verified")