# -*- coding: utf-8 -*-

import names
from common import *

def main():
    test.log("This TC Contains SVV tags from POP-LOG-001 to POP-LOG-003")
    select_wired_footswitch()

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel).text), "Log off")

    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Are_you_sure_you_want_to_log_off_the_system_div_QLabel_2).text), "<div style=\"line-height:130%\">Are you sure you want to log off the system?</div>")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_13).text), "No")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_4).text), "Yes")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_13))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_4))
    test.compare(str(waitForObjectExists(names.header_text_QLabel).text), "LOGIN")
