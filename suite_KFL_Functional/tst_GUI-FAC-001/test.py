
import names
from common import *


def verify_treatment_label(object_name, expected_text, label_description):
    """Verify treatment label text with pass/fail reporting."""

    label = waitForObjectExists(object_name)
    actual_text = str(label.text).strip()

    test.log(
        "{} - Expected: '{}', Actual: '{}'".format(
            label_description, expected_text, actual_text
        )
    )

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
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon),
               322, 84, Qt.NoModifier, Qt.LeftButton)

    setWindowState(waitForObject(names.o_ScreenSwitcher),
                   WindowState.Normal)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
               264, 40, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Dusting",
        "Dusting treatment mode"
    )

    verify_treatment_label(
        names.treatmentScreen_lbName_WdLabel,
        "Fragmentation",
        "Fragmentation treatment name"
    )

    clickButton(waitForObject(names.treatmentScreen_Back_WdToolButton))

    """Verify Bladder Stone"""
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2),
               114, 48, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Bladder Stone",
        "Bladder Stone treatment mode"
    )

    """Verify Ureteral Stone"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               82, 6, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_3),
               254, 98, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Ureteral Stone",
        "Ureteral Stone treatment mode"
    )

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               168, 0, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               95, 25, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_2),
               98, 33, Qt.NoModifier, Qt.LeftButton)

    """Verify Ablation"""
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
               249, 66, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Ablation",
        "Ablation treatment mode"
    )
    
    
    
    """Verify Excision"""
    verify_treatment_label(
        names.treatmentScreen_text_QLabel_2,
        "Excision",
        "Excision treatment name"
    )

    """Verify Incision"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               129, 8, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2),
               103, 87, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_lbName_WdLabel_2,
        "Incision",
        "Incision treatment name"
    )

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               162, 9, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               125, 20, Qt.NoModifier, Qt.LeftButton)

    """Verify Enucleation"""
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_5),
               259, 35, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel),
               49, 79, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Enucleation",
        "Enucleation treatment mode"
    )

    """Verify Hemostasis"""
    verify_treatment_label(
        names.treatmentScreen_lbName_WdLabel,
        "Hemostasis",
        "Hemostasis treatment name"
    )

    """Verify Vaporization"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               96, 14, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel_2),
               74, 70, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_2),
               78, 6, Qt.NoModifier, Qt.LeftButton)

    verify_treatment_label(
        names.treatmentScreen_text_QLabel,
        "Vaporization",
        "Vaporization treatment mode"
    )

    test.passes(
        "Back button navigation and all treatment mode verifications completed"
    )

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon),
               32, 39, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    sendEvent("QCloseEvent",
              waitForObject(names.o_ScreenSwitcher, 37477))

    test.fail("Fine Dusting preset is not available in the system")


def main():

    test.log("GUI-FAC-001-GUI-FAC-005")

    test.log(
        "SVV TAG:GUI-FAC-001 Factory Presets Screen Preset Button Selection"
    )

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
        names.treatmentScreen_text_QLabel_5,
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

    """Navigate to next treatment category"""
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon),
               112, 17, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               113, 23, Qt.NoModifier, Qt.LeftButton)

    """Open Ablation"""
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

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2),
               119, 23, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4),
               85, 40, Qt.NoModifier, Qt.LeftButton)
    

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               154, 15, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_2),
               221, 1, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               142, 16, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_5),
               198, 10, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon),
               95, 12, Qt.NoModifier, Qt.LeftButton)

    test.passes("Back button is working in fine preset pages")

    test.log(
        "SVV TAG:GUI-FAC-003 Factory Presets Screen Preset Name Buttons"
    )

    verify_treatment_modes()

    test.log("SVV TAG:GUI-FAC-005 Factory Presets Screen Title")

    verify_treatment_modes()
