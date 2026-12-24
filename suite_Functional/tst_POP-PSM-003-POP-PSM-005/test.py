# -*- coding: utf-8 -*-

import names
from common import *

def main():
    test.log("This TC Contains SVV tag POP-PSM-003 to POP-PSM-005")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Left: Select Mode")
    test.compare(str(waitForObjectExists(names.wdCentral_Standard_PulseModeButton).text), "Standard")
    test.compare(str(waitForObjectExists(names.wdCentral_MRP_PulseModeButton).text), "MRP")
    test.compare(str(waitForObjectExists(names.wdCentral_Fine_Particle_PulseModeButton).text), "Fine Particle")
    test.compare(str(waitForObjectExists(names.wdCentral_Large_Particle_PulseModeButton).text), "Large Particle")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_3, 36492))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Right: Select Mode")
    test.compare(str(waitForObjectExists(names.wdCentral_Standard_PulseModeButton).text), "Standard")
    test.compare(str(waitForObjectExists(names.wdCentral_MRP_PulseModeButton).text), "MRP")
    test.compare(str(waitForObjectExists(names.wdCentral_Fine_Particle_PulseModeButton).text), "Fine Particle")
    test.compare(str(waitForObjectExists(names.wdCentral_Large_Particle_PulseModeButton).text), "Large Particle")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_2))

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel))
    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Left: Select Mode")
    test.compare(str(waitForObjectExists(names.wdCentral_Standard_PulseModeButton).text), "Standard")
    test.compare(str(waitForObjectExists(names.wdCentral_Continuous_Wave_PulseModeButton).text), "Continuous Wave")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Ablate_PulseModeButton).text), "Tissue Ablate")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Cut_PulseModeButton).text), "Tissue Cut")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))


    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Right: Select Mode")
    test.compare(str(waitForObjectExists(names.wdCentral_Standard_PulseModeButton).text), "Standard")
    test.compare(str(waitForObjectExists(names.wdCentral_Continuous_Wave_PulseModeButton).text), "Continuous Wave")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Ablate_PulseModeButton).text), "Tissue Ablate")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Cut_PulseModeButton).text), "Tissue Cut")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel_2))
    
    navigate_bph_to_enucleation()

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Left: Select Mode")
    test.compare(str(waitForObjectExists(names.wdCentral_Standard_PulseModeButton).text), "Standard")
    test.compare(str(waitForObjectExists(names.wdCentral_Continuous_Wave_PulseModeButton).text), "Continuous Wave")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Cut_PulseModeButton).text), "Tissue Cut")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Ablate_PulseModeButton).text), "Tissue Ablate")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    mouseClick(waitForObject(names.pulseModeWidget_lbText_QLabel_3))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Right: Select Mode")
    test.compare(str(waitForObjectExists(names.wdCentral_Standard_PulseModeButton).text), "Standard")
    test.compare(str(waitForObjectExists(names.wdCentral_Continuous_Wave_PulseModeButton).text), "Continuous Wave")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Cut_PulseModeButton).text), "Tissue Cut")
    test.compare(str(waitForObjectExists(names.wdCentral_Tissue_Ablate_PulseModeButton).text), "Tissue Ablate")
    mouseClick(waitForObject(names.wdPopup_wdBottom_QWidget_5))
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4))
    test.compare(str(waitForObjectExists(names.homeScreen_lbText_QLabel).text), "Lithotripsy")
    test.compare(str(waitForObjectExists(names.homeScreen_lbText_QLabel_2).text), "Soft Tissue")
    test.compare(str(waitForObjectExists(names.homeScreen_lbText_QLabel_5).text), "BPH")


