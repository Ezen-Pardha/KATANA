import names
from common import *

def verify_pulse_mode_localization():

    pulse_modes = [
        {
            "icon": names.wdCentral_lbIcon_WdIcon_3,
            "title": "MRP",
            "description": "Two part pulse intended to reduce stone retropulsion",
            "warning": "Average power will be maintained but pulse energy will be increased. Check settings prior to firing the laser."
        },
        {
            "icon": names.wdCentral_lbIcon_WdIcon_4,
            "title": "Fine Particle",
            "description": "A multi-part pulse intended to maximize stone ablation rates",
            "warning": "Average power will be increased. Check settings prior to firing the laser."
        },
        {
            "icon": names.wdCentral_lbIcon_WdIcon_5,
            "title": "Large Particle",
            "description": "A multi-part pulse intended to maximize stone fragmentation",
            "warning": "Average power will be increased. Check settings prior to firing the laser."
        },
        {
            "icon": names.wdCentral_lbIcon_WdIcon_7,
            "title": "Continuous Wave",
            "description": "Continuous laser emission for a slightly deeper effect, best suited for tissue vaporization or ablation. May result in more tissue discoloration than pulsed emission",
            "warning": "Average power will be increased. Check settings prior to firing the laser."
        },
        {
            "icon": names.wdPopup_lbIcon_WdIcon_6,
            "title": "Tissue Cut",
            "description": "A multi-part pulse intended to aid in mechanical tissue separation and reduce charring of the tissue",
            "warning": "Average power will be increased. Check settings prior to firing the laser."
        },
        {
            "icon": names.wdCentral_lbIcon_WdIcon_6,
            "title": "Tissue Ablate",
            "description": "A multi-part pulse intended to precisely vaporize tissue",
            "warning": "Average power will be increased. Check settings prior to firing the laser."
        }
    ]

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_3))
    clickButton(waitForObject(names.pulseModeWidget_btPulseMode_PulseModeButton))

    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text),
        "Left: Select Mode"
    )

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
        "Standard"
    )

    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
        "Standard pulsed (square-shaped) laser emission"
    )

    for mode in pulse_modes:
        mouseClick(waitForObject(mode["icon"]))
        test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
            mode["title"]
        )

        test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
            mode["description"]
        )

        test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text),
            mode["warning"]
        )

    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_15).text),
        "OK"
    )

    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_16).text),
        "Cancel"
    )

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_16))
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text),
        "Right: Select Mode"
    )

    test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
        "Standard"
    )

    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
        "Standard pulsed (square-shaped) laser emission"
    )

    for mode in pulse_modes:
        mouseClick(waitForObject(mode["icon"]))
        test.compare(str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
            mode["title"]
        )

        test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
            mode["description"]
        )

        test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text),
            mode["warning"]
        )

    clickButton(waitForObject(names.wdCentral_Tissue_Ablate_PulseModeButton))

    test.compare(
        str(waitForObjectExists(names.wdCentral_titleLabel_QLabel).text),
        "Tissue Ablate"
    )

    test.compare(str(waitForObjectExists(names.wdCentral_descriptionLabel_QLabel).text),
        "A multi-part pulse intended to precisely vaporize tissue"
    )

    test.compare(str(waitForObjectExists(names.wdCentral_lbHeaderRightText_QLabel).text),
        "Average power will be increased. Check settings prior to firing the laser."
    )

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_16))
    
def main():

    test.log("This Test case contains the SVV tags POP-PSM-001 to POP-PSM-002")
    select_wired_footswitch()
    verify_pulse_mode_localization()
    test.passes("Pulse mode button Checked")
    
    