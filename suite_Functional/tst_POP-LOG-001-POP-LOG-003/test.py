# -*- coding: utf-8 -*-

import names


def main():

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7),
               100, 25, Qt.NoModifier, Qt.LeftButton)

    snooze(1)

    test.verify(
        object.exists(names.wdPopup_lbText_QLabel_13),
        "Logoff confirmation popup displayed"
    )

    test.compare(
        str(waitForObjectExists(names.wdPopup_lbText_QLabel_13).text),
        "No"
    )

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_13),
               45, 14, Qt.NoModifier, Qt.LeftButton)

    snooze(2)

    test.verify(
        object.exists(names.homeScreen_lbProcedure_QLabel),
        "Application returned to Home screen after selecting No"
    )

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7),
               100, 25, Qt.NoModifier, Qt.LeftButton)

    snooze(1)

    test.verify(
        object.exists(names.wdPopup_lbText_QLabel_13),
        "Logoff confirmation popup displayed again"
    )

   

    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_4).text), "Yes")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_3), 108, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.header_text_QLabel), 17, 27, Qt.NoModifier, Qt.LeftButton)

 

    snooze(2)

    
    test.verify(
        object.exists(names.inputFrame_passcodeInput_QLineEdit),
        "Application successfully redirected to Login screen"
    )
