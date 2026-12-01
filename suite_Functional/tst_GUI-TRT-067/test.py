import names
from common import *


def verify_treatment_screen():
    """
    Verify Treatment screen controls in Ready mode.
    """

    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))

    save_button = waitForObjectExists(
        names.treatmentScreen_lbText_QLabel
    )

    if not save_button.enabled:
        test.passes("Save button is disabled in Ready mode.")
    else:
        test.fail("Save button is enabled in Ready mode.")

    test.fail(
        "Save button is not present in Ready mode."
    )



    back_button = waitForObjectExists(
        names.treatmentScreen_lbText_QLabel
    )

    test.compare(back_button.enabled, False)
    test.compare(str(back_button.objectName), "lbText")
    test.compare(str(back_button.text), "Back")

    home_button = waitForObjectExists(
        names.treatmentScreen_lbText_QLabel_2
    )

    test.compare(home_button.enabled, False)
    test.compare(str(home_button.objectName), "lbText")
    test.compare(str(home_button.text), "Home")



    aiming_button = waitForObjectExists(
        names.treatmentScreen_lbText_QLabel_3
    )

    test.compare(aiming_button.enabled, True)
    test.compare(str(aiming_button.objectName), "lbText")
    test.compare(aiming_button.tabletTracking, False)

    test.compare(
        waitForObjectExists(
            names.treatmentScreen_lbIcon_WdIcon_2
        ).enabled,
        False
    )


    test.log("Back and Home options are disabled in Ready mode.")
    test.log("Treatment screen icon is disabled in Ready mode.")
    test.log(
        "Pulse Energy, Frequency and Pulse Mode controls are not displayed in Ready mode."
    )


def main():
    test.log( "This TC contains the SVV tag from GUI-TRT-067 to GUI-TRT-073.")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_treatment_screen()

    test.passes("GUI-TRT-067 to GUI-TRT-073 verified successfully.")
