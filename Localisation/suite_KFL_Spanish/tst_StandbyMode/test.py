import names
from common import *

def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_11),
        waitForObjectExists(names.treatmentScreen_text_QLabel),
        waitForObjectExists(names.treatmentScreen_text_QLabel_2),
        waitForObjectExists(names.pulseModeWidget_text_QLabel),
        waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel),
        waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel),
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_2),
        waitForObjectExists(names.treatmentScreen_lbText_QLabel_3),
        waitForObjectExists(names.treatmentScreen_lbText_QLabel),
        waitForObjectExists(names.treatmentScreen_text_QLabel_3),
        waitForObjectExists(names.treatmentScreen_text_QLabel_4),
        waitForObjectExists(names.treatmentScreen_Standby_WdPushButton),
        waitForObjectExists(names.treatmentScreen_Ready_WdPushButton),
        waitForObjectExists(names.pulseModeWidget_lbText_QLabel),
        waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2),
        waitForObjectExists(names.pulseModeWidget_text_QLabel_2),
        waitForObjectExists(names.pulseModeWidget_lbText_QLabel_3),
        waitForObjectExists(names.pulseModeWidget_lbText_QLabel_4)
    ]

    expected_strings = [
        "remaining",
        "Left pedal",
        "Left",
        "Power",
        "Total energy ",
        "Total laser Time",
        "Home",
        "Back",
        "Right pedal",
        "Right",
        "Standby",
        "Ready",
        "Standard",
        "power",
        "Power",
        "Standard",
        "power"
    ]

    validate_localization(
        objects,
        "Standard",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home>>Manual>>Standby")

    select_wired_footswitch()
    settings_to_languages()

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5))

    test.compare(str(waitForObjectExists(names.treatmentScreen_Standby_WdPushButton).text).replace("\n", " ").strip(), 
                 "En espera")
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_2).text).replace("\n", " ").strip(), 
                 "Potencia máxima")
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_4).text).replace("\n", " ").strip(), 
                 "Potencia máxima")


    verify_login_localization("Spanish")
    
    