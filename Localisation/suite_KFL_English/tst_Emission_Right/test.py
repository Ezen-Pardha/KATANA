import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel),
        waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel),
        waitForObjectExists(names.wdTitleBar_text_QLabel_13),
        waitForObjectExists(names.treatmentScreen_Emission_WdPushButton)
    ]

    expected_strings = [
    "Total laser time ",
    "Total energy ",
    "remaining",
    "Emission"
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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5), 236, 107, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))
    verify_login_localization("English")
    test.fail("Unable to read an individual string from the screen; instead, it is reading the entire screen content.")
    
    
