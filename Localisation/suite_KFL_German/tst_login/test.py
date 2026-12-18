# -*- coding: utf-8 -*-

import names
from common import *

def verify_login_localization(language):

    objects = [
    waitForObjectExists(names.header_text_QLabel)
]

    expected_strings = [
    "LOGIN"
]

    validate_localization(
        objects,
        "Login Screen",
        expected_strings,
        language,
        EXCEL_PATH
    )
    
def main():
    select_wired_footswitch()
    settings_to_languages()
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7))
    
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5))
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_4))
    
    verify_login_localization("German")

    
