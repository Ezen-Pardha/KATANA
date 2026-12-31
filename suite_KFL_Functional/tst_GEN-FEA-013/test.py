
import names
from common import *
def main():
    test.log("This TC Contains the SVV tag from GEN-FEA-013")
    select_wired_footswitch()
    settings_to_system_setup()

    test.compare(str(waitForObjectExists(names.userSettingsWidget_text_QLabel_4).text), "Volume")
    clickButton(waitForObject(names.userSettingsWidget_btIncrease_WdPushButton_2))
    test.passes("Volume increased successfully after clicking '+' button")
    
    clickButton(waitForObject(names.userSettingsWidget_btIncrease_WdPushButton_2))
    test.passes("Volume increased successfully after clicking '+' button")
    
    clickButton(waitForObject(names.userSettingsWidget_btIncrease_WdPushButton_2))
    test.passes("Volume increased successfully after clicking '+' button")
    
    clickButton(waitForObject(names.userSettingsWidget_btDecrease_WdPushButton))
    test.passes("Volume decreased successfully after clicking '-' button")
    
    clickButton(waitForObject(names.userSettingsWidget_btDecrease_WdPushButton))
    test.passes("Volume decreased successfully after clicking '-' button")
    
    clickButton(waitForObject(names.userSettingsWidget_btDecrease_WdPushButton))
    test.passes("Volume decreased successfully after clicking '-' button")

    # test.breakpoint()
