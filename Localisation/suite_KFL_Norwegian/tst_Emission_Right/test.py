import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel),
        waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel),
        waitForObjectExists(names.wdTitleBar_text_QLabel_11)
    ]

    expected_strings = [
    "Total laser time ",
    "Total energy ",
    "remaining"
]

    validate_localization(
        objects,
        "Standard",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home>>Manual>>Ready>>Emission")

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5))
    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))
    
    verify_login_localization("Norwegian")
    test.fail("Unable to read an individual string from the screen; instead, it is reading the entire screen content.")
    
    
