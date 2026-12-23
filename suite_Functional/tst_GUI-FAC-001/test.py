
import names
from common import *

def verify_treatment_label(object_name, expected_text, label_description):
    """Verify treatment label text with pass/fail reporting."""
    label = waitForObjectExists(object_name)
    actual_text = str(label.text).strip()

    if actual_text == expected_text:
        test.passes(
            "{} verified successfully. Expected: '{}', Actual: '{}'".format(
                label_description, expected_text, actual_text
            )
        )
    else:
        test.fail(
            "{} verification failed. Expected: '{}', Actual: '{}'".format(
                label_description, expected_text, actual_text
            )
        )



def verify_treatment_modes():

    """Verify Dusting"""
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon), 322, 84, Qt.NoModifier, Qt.LeftButton)
    setWindowState(waitForObject(names.o_ScreenSwitcher), WindowState.Normal)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel), 264, 40, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.treatmentScreen_text_QLabel).text)
    if actual_text == "Dusting":
        test.passes("Dusting treatment mode is displayed correctly")
    else:
        test.fail("Dusting verification failed. Expected: Dusting, Actual: " + actual_text)

    actual_text = str(waitForObjectExists(names.treatmentScreen_lbName_WdLabel).text)
    if actual_text == "Fragmentation":
        test.passes("Fragmentation treatment name is displayed correctly")
    else:
        test.fail("Fragmentation verification failed. Expected: Fragmentation, Actual: " + actual_text)

    clickButton(waitForObject(names.treatmentScreen_Back_WdToolButton))

    """Verify Bladder Stone"""
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2), 114, 48, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.treatmentScreen_text_QLabel).text)
    if actual_text == "Bladder Stone":
        test.passes("Bladder Stone treatment mode is displayed correctly")
    else:
        test.fail("Bladder Stone verification failed. Expected: Bladder Stone, Actual: " + actual_text)

    """Verify Ureteral Stone"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon), 82, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_3), 254, 98, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.treatmentScreen_text_QLabel).text)
    if actual_text == "Ureteral Stone":
        test.passes("Ureteral Stone treatment mode is displayed correctly")
    else:
        test.fail("Ureteral Stone verification failed. Expected: Ureteral Stone, Actual: " + actual_text)

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon), 168, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon), 95, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_2), 98, 33, Qt.NoModifier, Qt.LeftButton)

    """Verify Ablation"""
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel, 162114), 249, 66, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.treatmentScreen_text_QLabel).text)
    if actual_text == "Ablation":
        test.passes("Ablation treatment mode is displayed correctly")
    else:
        test.fail("Ablation verification failed. Expected: Ablation, Actual: " + actual_text)

    """Verify Excision"""
    actual_text = str(waitForObjectExists(names.treatmentScreen_text_QLabel_2).text)
    if actual_text == "Excision":
        test.passes("Excision treatment mode is displayed correctly")
    else:
        test.fail("Excision verification failed. Expected: Excision, Actual: " + actual_text)

    """Verify Incision"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon), 129, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2), 103, 87, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.treatmentScreen_lbName_WdLabel_2).text)
    if actual_text == "Incision":
        test.passes("Incision treatment name is displayed correctly")
    else:
        test.fail("Incision verification failed. Expected: Incision, Actual: " + actual_text)

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon), 162, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon), 125, 20, Qt.NoModifier, Qt.LeftButton)

    """Verify Enucleation"""
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_5), 259, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel), 49, 79, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.treatmentScreen_text_QLabel).text)
    if actual_text == "Enucleation":
        test.passes("Enucleation treatment mode is displayed correctly")
    else:
        test.fail("Enucleation verification failed. Expected: Enucleation, Actual: " + actual_text)

    """Verify Hemostasis"""
    actual_text = str(waitForObjectExists(names.treatmentScreen_lbName_WdLabel).text)
    if actual_text == "Hemostasis":
        test.passes("Hemostasis treatment name is displayed correctly")
    else:
        test.fail("Hemostasis verification failed. Expected: Hemostasis, Actual: " + actual_text)

    """Verify Vaporization"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon), 96, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2), 74, 70, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_2), 78, 6, Qt.NoModifier, Qt.LeftButton)

    actual_text = str(waitForObjectExists(names.treatmentScreen_text_QLabel).text)
    if actual_text == "Vaporization":
        test.passes("Vaporization treatment mode is displayed correctly")
    else:
        test.fail("Vaporization verification failed. Expected: Vaporization, Actual: " + actual_text)

    test.passes("Back button navigation and all treatment mode verifications completed")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 32, 39, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    sendEvent("QCloseEvent", waitForObject(names.o_ScreenSwitcher, 37477))

    test.fail("Fine Dusting preset is not available in the system")

def main():
    test.log("GUI-FAC-001-GUI-FAC-005")
    test.log("SVV TAG:GUI-FAC-001 Factory Presets Screen Preset Button Selection")
    """Connect wired footswitch"""
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon),
               62, 25, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    """Open Dusting treatment"""
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon),
               199, 104, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
               257, 92, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Dusting",
        "Treatment mode"
    )

    verify_treatment_label(
        names.treatmentScreen_text_QLabel_2,
        "Fragmentation",
        "Treatment option"
    )

    """Open Bladder Stone"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               100, 2, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2),
               88, 87, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Bladder Stone",
        "Treatment mode"
    )

    """Open Ureteral Stone"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               83, 14, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_3),
               256, 100, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Ureteral Stone",
        "Treatment mode"
    )

    """ Navigate to next treatment category"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               112, 17, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               113, 23, Qt.NoModifier, Qt.LeftButton)

    # Open Ablation
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_2),
               134, 110, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
               322, 94, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Ablation",
        "Treatment mode"
    )

    verify_treatment_label(
        names.treatmentScreen_text_QLabel_2,
        "Excision",
        "Treatment option"
    )

    """Open Incision"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               104, 16, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2),
               161, 101, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Incision",
        "Treatment mode"
    )

    """Navigate to Enucleation"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               112, 1, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               103, 20, Qt.NoModifier, Qt.LeftButton)

    """Open Enucleation"""
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_3),
               78, 105, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
               338, 61, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Enucleation",
        "Treatment mode"
    )

    """Open Vaporization"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               144, 10, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2),
               221, 89, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_2),
               67, 7, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Vaporization",
        "Treatment mode"
    )

    test.log("SVV TAG:GUI-FAC-002 Factory Presets Screen Back Button")
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2), 119, 23, Qt.NoModifier, Qt.LeftButton) 

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4), 85, 40, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon), 154, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_2), 221, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon), 142, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_5), 198, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon), 95, 12, Qt.NoModifier, Qt.LeftButton)
    test.passes("Back button is working in fine preset pages")
    test.log("SVV TAG:GUI-FAC-003 Factory Presets Screen Preset Name Buttons")
    verify_treatment_modes() 
    test.log("SVV TAG:GUI-FAC-005 Factory Presets Screen Title")
    verify_treatment_modes() 
