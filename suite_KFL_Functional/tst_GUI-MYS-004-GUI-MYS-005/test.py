import names
from common import *


def main():
    test.log("The TC contains the SVV tag from GUI-ETS-001 to GUI-ETS-004")
    select_wired_footswitch()
    
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_13).text), "Default > My Preferences")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15))
    test.compare(str(waitForObjectExists(names.physicianPresetsScreen_lbSelectPreset_QLabel).text), "Default Presets")
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_14).text), "Home > Default")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_12))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_15))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")

