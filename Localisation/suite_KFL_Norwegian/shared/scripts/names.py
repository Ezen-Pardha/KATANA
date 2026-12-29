# encoding: UTF-8

from objectmaphelper import *

o_ScreenSwitcher = {"type": "ScreenSwitcher", "unnamed": 1, "visible": 1}
homeScreen_HomeScreen = {"name": "HomeScreen", "type": "HomeScreen", "visible": 1, "window": o_ScreenSwitcher}
homeScreen_WdPopup_FiberVerificationPopup = {"container": homeScreen_HomeScreen, "name": "WdPopup", "type": "FiberVerificationPopup", "visible": 1}
wdPopup_lbText_QLabel = {"container": homeScreen_WdPopup_FiberVerificationPopup, "name": "lbText", "type": "QLabel", "visible": 1}
homeScreen_FootswitchPopup_FootswitchPopup = {"container": homeScreen_HomeScreen, "name": "FootswitchPopup", "type": "FootswitchPopup", "visible": 1}
footswitchPopup_pbWired_WdPushButton = {"container": homeScreen_FootswitchPopup_FootswitchPopup, "name": "pbWired", "type": "WdPushButton", "visible": 1}
wdPopup_lbIcon_WdIcon = {"container": homeScreen_WdPopup_FiberVerificationPopup, "name": "lbIcon", "type": "WdIcon", "visible": 1}
homeScreen_lbIcon_WdIcon = {"container": homeScreen_HomeScreen, "name": "lbIcon", "occurrence": 3, "type": "WdIcon", "visible": 1}
factoryPresetSelectionScreen_FactoryPresetSelectionScreen = {"name": "FactoryPresetSelectionScreen", "type": "FactoryPresetSelectionScreen", "visible": 1, "window": o_ScreenSwitcher}
factoryPresetSelectionScreen_WdScrollArea_WdPresetView = {"container": factoryPresetSelectionScreen_FactoryPresetSelectionScreen, "name": "WdScrollArea", "type": "WdPresetView", "visible": 1}
wdScrollArea_lbText_WdOutlinedLabel = {"container": factoryPresetSelectionScreen_WdScrollArea_WdPresetView, "name": "lbText", "type": "WdOutlinedLabel", "visible": 1}
treatmentScreen_TreatmentScreen = {"name": "TreatmentScreen", "type": "TreatmentScreen", "visible": 1, "window": o_ScreenSwitcher}
treatmentScreen_lbIcon_WdIcon = {"container": treatmentScreen_TreatmentScreen, "name": "lbIcon", "occurrence": 6, "type": "WdIcon", "visible": 1}
factoryPresetSelectionScreen_wdToolBar_WdToolBar = {"container": factoryPresetSelectionScreen_FactoryPresetSelectionScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame = {"container": factoryPresetSelectionScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon = {"container": wdToolBar_frLeftButtons_QFrame, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdScrollArea_lbText_WdOutlinedLabel_2 = {"container": factoryPresetSelectionScreen_WdScrollArea_WdPresetView, "name": "lbText", "occurrence": 2, "type": "WdOutlinedLabel", "visible": 1}
homeScreen_lbText_QLabel = {"container": homeScreen_HomeScreen, "name": "lbText", "occurrence": 3, "type": "QLabel", "visible": 1}
wdScrollArea_lbText_WdOutlinedLabel_3 = {"container": factoryPresetSelectionScreen_WdScrollArea_WdPresetView, "name": "lbText", "occurrence": 3, "type": "WdOutlinedLabel", "visible": 1}
treatmentScreen_lbText_QLabel = {"container": treatmentScreen_TreatmentScreen, "name": "lbText", "occurrence": 6, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel = {"container": wdToolBar_frLeftButtons_QFrame, "name": "lbText", "type": "QLabel", "visible": 1}
homeScreen_lbText_QLabel_2 = {"container": homeScreen_HomeScreen, "name": "lbText", "occurrence": 4, "type": "QLabel", "visible": 1}
homeScreen_lbIcon_WdIcon_2 = {"container": homeScreen_HomeScreen, "name": "lbIcon", "occurrence": 4, "type": "WdIcon", "visible": 1}
homeScreen_lbIcon_WdIcon_3 = {"container": homeScreen_HomeScreen, "name": "lbIcon", "occurrence": 5, "type": "WdIcon", "visible": 1}
wdPopup_CautionPopup = {"name": "WdPopup", "type": "CautionPopup", "visible": 1, "window": o_ScreenSwitcher}
wdPopup_lbText_QLabel_2 = {"container": wdPopup_CautionPopup, "name": "lbText", "type": "QLabel", "visible": 1}
homeScreen_lbText_QLabel_3 = {"container": homeScreen_HomeScreen, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
homeScreen_lbIcon_WdIcon_4 = {"container": homeScreen_HomeScreen, "name": "lbIcon", "type": "WdIcon", "visible": 1}
individualPresetScreen_IndividualPresetScreen = {"name": "IndividualPresetScreen", "type": "IndividualPresetScreen", "visible": 1, "window": o_ScreenSwitcher}
individualPresetScreen_wdToolBar_WdToolBar = {"container": individualPresetScreen_IndividualPresetScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame = {"container": individualPresetScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon = {"container": wdToolBar_frRightButtons_QFrame, "name": "lbIcon", "type": "WdIcon", "visible": 1}
physicianEditScreen_PhysicianEditScreen = {"name": "PhysicianEditScreen", "type": "PhysicianEditScreen", "visible": 1, "window": o_ScreenSwitcher}
physicianEditScreen_wdToolBar_WdToolBar = {"container": physicianEditScreen_PhysicianEditScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_2 = {"container": physicianEditScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon_2 = {"container": wdToolBar_frRightButtons_QFrame_2, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
keyboardPopup_KeyboardPopup = {"name": "KeyboardPopup", "type": "KeyboardPopup", "visible": 1, "window": o_ScreenSwitcher}
keyboardPopup_btOk_WdToolButton = {"container": keyboardPopup_KeyboardPopup, "name": "btOk", "type": "WdToolButton", "visible": 1}
keyboardPopup_p_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "p", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_r_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "r", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_e_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "e", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_s_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "s", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_t_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "t", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_lbText_QLabel = {"container": keyboardPopup_KeyboardPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
keyboardPopup_lbIcon_WdIcon = {"container": keyboardPopup_KeyboardPopup, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
wdPopup_GenericPopup = {"name": "WdPopup", "type": "GenericPopup", "visible": 1, "window": o_ScreenSwitcher}
genericPopup_lbTitle_WdLabel = {"container": wdPopup_GenericPopup, "name": "lbTitle", "type": "WdLabel", "visible": 1}
genericPopup_btAccept_WdToolButton = {"container": wdPopup_GenericPopup, "name": "btAccept", "type": "WdToolButton", "visible": 1}
wdPopup_lbIcon_WdIcon_2 = {"container": wdPopup_GenericPopup, "name": "lbIcon", "type": "WdIcon", "visible": 1}
frRightButtons_wdBottom_QWidget = {"container": wdToolBar_frRightButtons_QFrame_2, "name": "wdBottom", "occurrence": 2, "type": "QWidget", "visible": 1}
wdPopup_lbText_QLabel_3 = {"container": wdPopup_GenericPopup, "name": "lbText", "type": "QLabel", "visible": 1}
frRightButtons_lbText_QLabel = {"container": wdToolBar_frRightButtons_QFrame, "name": "lbText", "type": "QLabel", "visible": 1}
homeScreen_wdToolBar_WdToolBar = {"container": homeScreen_HomeScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_3 = {"container": homeScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon_3 = {"container": wdToolBar_frRightButtons_QFrame_3, "name": "lbIcon", "type": "WdIcon", "visible": 1}
settingsScreen_SettingsScreen = {"name": "SettingsScreen", "type": "SettingsScreen", "visible": 1, "window": o_ScreenSwitcher}
settingsScreen_WdScrollArea_WdButtonGridView = {"container": settingsScreen_SettingsScreen, "name": "WdScrollArea", "type": "WdButtonGridView", "visible": 1}
wdScrollArea_btDownArrow_WdPushButton = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "btDownArrow", "type": "WdPushButton", "visible": 1}
wdScrollArea_text_QLabel = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
systemTestScreen_SystemTestScreen = {"name": "SystemTestScreen", "type": "SystemTestScreen", "visible": 1, "window": o_ScreenSwitcher}
systemTestScreen_wdToolBar_WdToolBar = {"container": systemTestScreen_SystemTestScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_2 = {"container": systemTestScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_2 = {"container": wdToolBar_frLeftButtons_QFrame_2, "name": "lbText", "type": "QLabel", "visible": 1}
frRightButtons_lbText_QLabel_2 = {"container": wdToolBar_frRightButtons_QFrame_3, "name": "lbText", "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_2 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
wdScrollArea_lbText_WdLabel = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "lbText", "occurrence": 4, "type": "WdLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_2 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "lbText", "occurrence": 3, "type": "WdLabel", "visible": 1}
wdScrollArea_text_QLabel_3 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 2, "type": "QLabel", "visible": 1}
wdScrollArea_item_0_WdButtonGridViewItem = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "item_0", "type": "WdButtonGridViewItem", "visible": 1}
systemSetupScreen_SystemSetupScreen = {"name": "SystemSetupScreen", "type": "SystemSetupScreen", "visible": 1, "window": o_ScreenSwitcher}
systemSetupScreen_wdTabWidget_WdTabWidget = {"container": systemSetupScreen_SystemSetupScreen, "name": "wdTabWidget", "type": "WdTabWidget", "visible": 1}
wdScrollArea_text_QLabel_4 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_3 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "lbText", "occurrence": 2, "type": "WdLabel", "visible": 1}
wdScrollArea_text_QLabel_5 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
physicianToEditPresetScreen_PhysicianToEditPresetScreen = {"name": "PhysicianToEditPresetScreen", "type": "PhysicianToEditPresetScreen", "visible": 1, "window": o_ScreenSwitcher}
physicianToEditPresetScreen_WdScrollArea_WdPhysicianView = {"container": physicianToEditPresetScreen_PhysicianToEditPresetScreen, "name": "WdScrollArea", "type": "WdPhysicianView", "visible": 1}
wdScrollArea_item_1_WdPhysicianViewItem = {"container": physicianToEditPresetScreen_WdScrollArea_WdPhysicianView, "name": "item_1", "type": "WdPhysicianViewItem", "visible": 1}
presetEditScreen_PresetEditScreen = {"name": "PresetEditScreen", "type": "PresetEditScreen", "visible": 1, "window": o_ScreenSwitcher}
presetEditScreen_wdToolBar_WdToolBar = {"container": presetEditScreen_PresetEditScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_4 = {"container": presetEditScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon_4 = {"container": wdToolBar_frRightButtons_QFrame_4, "name": "lbIcon", "occurrence": 3, "type": "WdIcon", "visible": 1}
presetPedalScreen_PresetPedalScreen = {"name": "PresetPedalScreen", "type": "PresetPedalScreen", "visible": 1, "window": o_ScreenSwitcher}
presetPedalScreen_wdToolBar_WdToolBar = {"container": presetPedalScreen_PresetPedalScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_5 = {"container": presetPedalScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon_5 = {"container": wdToolBar_frRightButtons_QFrame_5, "name": "lbIcon", "type": "WdIcon", "visible": 1}
summaryPresetScreen_SummaryPresetScreen = {"name": "SummaryPresetScreen", "type": "SummaryPresetScreen", "visible": 1, "window": o_ScreenSwitcher}
summaryPresetScreen_lbText_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbText", "type": "QLabel", "visible": 1}
summaryPresetScreen_wdToolBar_WdToolBar = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_6 = {"container": summaryPresetScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon_6 = {"container": wdToolBar_frRightButtons_QFrame_6, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdToolBar_frLeftButtons_QFrame_3 = {"container": summaryPresetScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_2 = {"container": wdToolBar_frLeftButtons_QFrame_3, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdToolBar_frLeftButtons_QFrame_4 = {"container": presetPedalScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_3 = {"container": wdToolBar_frLeftButtons_QFrame_4, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdToolBar_frLeftButtons_QFrame_5 = {"container": presetEditScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_4 = {"container": wdToolBar_frLeftButtons_QFrame_5, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdScrollArea_lbIcon_QLabel = {"container": physicianToEditPresetScreen_WdScrollArea_WdPhysicianView, "name": "lbIcon", "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_6 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "text", "type": "QLabel", "visible": 1}
keyboardPopup_k_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "k", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_a_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "a", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_n_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "n", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_h_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "h", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_u_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "u", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_v_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "v", "type": "KeyButton", "unnamed": 1, "visible": 1}
wdPopup_wdFooter_QWidget = {"container": homeScreen_WdPopup_FiberVerificationPopup, "name": "wdFooter", "type": "QWidget", "visible": 1}
wdPopup_wdBottom_QWidget = {"container": homeScreen_WdPopup_FiberVerificationPopup, "name": "wdBottom", "type": "QWidget", "visible": 1}
wdPopup_btAccept_WdToolButton = {"container": homeScreen_WdPopup_FiberVerificationPopup, "name": "btAccept", "type": "WdToolButton", "visible": 1}
frRightButtons_lbText_QLabel_3 = {"container": wdToolBar_frRightButtons_QFrame_2, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_4 = {"container": settingsScreen_WdScrollArea_WdButtonGridView, "name": "lbText", "type": "WdLabel", "visible": 1}
wdToolBar_frLeftButtons_QFrame_6 = {"container": physicianEditScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_5 = {"container": wdToolBar_frLeftButtons_QFrame_6, "name": "lbIcon", "type": "WdIcon", "visible": 1}
homeScreen_lbText_QLabel_4 = {"container": homeScreen_HomeScreen, "name": "lbText", "type": "QLabel", "visible": 1}
wdToolBar_frLeftButtons_QFrame_7 = {"container": individualPresetScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_6 = {"container": wdToolBar_frLeftButtons_QFrame_7, "name": "lbIcon", "type": "WdIcon", "visible": 1}
keyboardPopup_wdBottom_QWidget = {"container": keyboardPopup_KeyboardPopup, "name": "wdBottom", "occurrence": 2, "type": "QWidget", "visible": 1}
frLeftButtons_lbText_QLabel_3 = {"container": wdToolBar_frLeftButtons_QFrame_6, "name": "lbText", "type": "QLabel", "visible": 1}
loginScreen_LoginScreen = {"name": "LoginScreen", "type": "LoginScreen", "visible": 1, "window": o_ScreenSwitcher}
loginScreen_mainFrame_QFrame = {"container": loginScreen_LoginScreen, "name": "mainFrame", "type": "QFrame", "visible": 1}
mainFrame_gbPasscode_QGroupBox = {"container": loginScreen_mainFrame_QFrame, "name": "gbPasscode", "type": "QGroupBox", "visible": 1}
gbPasscode_inputFrame_PasscodeInputWidget = {"container": mainFrame_gbPasscode_QGroupBox, "name": "inputFrame", "type": "PasscodeInputWidget", "visible": 1}
inputFrame_numpad_Numpad = {"container": gbPasscode_inputFrame_PasscodeInputWidget, "name": "numpad", "type": "Numpad", "visible": 1}
numpad_pbTopLeft_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbTopLeft", "type": "NumpadButton", "visible": 1}
numpad_pbMiddleLeft_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbMiddleLeft", "type": "NumpadButton", "visible": 1}
numpad_pbBottomLeft_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbBottomLeft", "type": "NumpadButton", "visible": 1}
wdToolBar_frLeftButtons_QFrame_8 = {"container": homeScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_7 = {"container": wdToolBar_frLeftButtons_QFrame_8, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdPopup_LogoffPopup = {"name": "WdPopup", "type": "LogoffPopup", "visible": 1, "window": o_ScreenSwitcher}
wdPopup_lbText_QLabel_4 = {"container": wdPopup_LogoffPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
numpad_pbBottomMiddle_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbBottomMiddle", "type": "NumpadButton", "visible": 1}
numpad_pbBottomRight_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbBottomRight", "type": "NumpadButton", "visible": 1}
systemSetupScreen_ServiceScreen = {"name": "SystemSetupScreen", "type": "ServiceScreen", "visible": 1, "window": o_ScreenSwitcher}
systemSetupScreen_wdTabWidget_WdTabWidget_2 = {"container": systemSetupScreen_ServiceScreen, "name": "wdTabWidget", "type": "WdTabWidget", "visible": 1}
systemSetupScreen_WdPushButton = {"container": systemSetupScreen_ServiceScreen, "type": "WdPushButton", "unnamed": 1, "visible": 1}
factoryPresetSelectionScreen_text_QLabel = {"container": factoryPresetSelectionScreen_FactoryPresetSelectionScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
frLeftButtons_Back_left_WdToolButton = {"container": wdToolBar_frLeftButtons_QFrame, "name": "Back_left", "type": "WdToolButton", "visible": 1}
individualPresetScreen_text_QLabel = {"container": individualPresetScreen_IndividualPresetScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_4 = {"container": wdToolBar_frLeftButtons_QFrame_7, "name": "lbText", "type": "QLabel", "visible": 1}
treatmentScreen_wdTitleBar_WdTitleBar = {"container": treatmentScreen_TreatmentScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel = {"container": treatmentScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_5 = {"container": wdToolBar_frLeftButtons_QFrame_8, "name": "lbText", "type": "QLabel", "visible": 1}
wdPopup_text_QLabel = {"container": wdPopup_LogoffPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_lbIcon_WdIcon_3 = {"container": wdPopup_LogoffPopup, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
systemSetupScreen_wdToolBar_WdToolBar = {"container": systemSetupScreen_ServiceScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_9 = {"container": systemSetupScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_8 = {"container": wdToolBar_frLeftButtons_QFrame_9, "name": "lbIcon", "type": "WdIcon", "visible": 1}
settingsScreen_wdTitleBar_WdTitleBar = {"container": settingsScreen_SettingsScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_2 = {"container": settingsScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
inputFrame_passcodeInput_QLineEdit = {"container": gbPasscode_inputFrame_PasscodeInputWidget, "name": "passcodeInput", "type": "QLineEdit", "visible": 1}
loginScreen_wdToolBar_WdToolBar = {"container": loginScreen_LoginScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frCenterButtons_QFrame = {"container": loginScreen_wdToolBar_WdToolBar, "name": "frCenterButtons", "type": "QFrame", "visible": 1}
frCenterButtons_lbMessage_QLabel = {"container": wdToolBar_frCenterButtons_QFrame, "name": "lbMessage", "type": "QLabel", "visible": 1}
systemSetupScreen_wdTitleBar_WdTitleBar = {"container": systemSetupScreen_ServiceScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_3 = {"container": systemSetupScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
systemSetupScreen_TabBarCustom = {"container": systemSetupScreen_ServiceScreen, "type": "TabBarCustom", "unnamed": 1, "visible": 1}
system_Configuration_TabItem = {"container": systemSetupScreen_TabBarCustom, "text": "System\nConfiguration", "type": "TabItem"}
systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget = {"container": systemSetupScreen_ServiceScreen, "name": "qt_tabwidget_stackedwidget", "type": "QStackedWidget", "visible": 1}
qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget = {"container": systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget, "name": "SystemConfigurationWidget", "type": "SystemConfigurationWidget", "visible": 1}
systemConfigurationWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "text", "type": "QLabel", "visible": 1}
systemConfigurationWidget_text_QLabel_2 = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
systemConfigurationWidget_text_QLabel_3 = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
systemConfigurationWidget_btResetPasscodeToDefault_WdToolButton = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "btResetPasscodeToDefault", "type": "WdToolButton", "visible": 1}
systemConfigurationWidget_btClearUserPresets_WdToolButton = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "btClearUserPresets", "type": "WdToolButton", "visible": 1}
systemConfigurationWidget_wdCentral_QWidget = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "wdCentral", "type": "QWidget", "visible": 1}
systemConfigurationWidget_wdRight_QWidget = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "wdRight", "type": "QWidget", "visible": 1}
systemConfigurationWidget_btSetDateTime_WdToolButton = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "btSetDateTime", "type": "WdToolButton", "visible": 1}
systemConfigurationWidget_text_QLabel_4 = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
systemConfigurationWidget_btDemoModeActive_WdToolButton = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "btDemoModeActive", "type": "WdToolButton", "visible": 1}
systemConfigurationWidget_text_QLabel_5 = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "text", "occurrence": 7, "type": "QLabel", "visible": 1}
systemConfigurationWidget_btClearLogs_WdToolButton = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "btClearLogs", "type": "WdToolButton", "visible": 1}
systemConfigurationWidget_lbText_QLabel = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "lbText", "type": "QLabel", "visible": 1}
systemSetupScreen_WdPopup_ChangeConfigPopup = {"container": systemSetupScreen_ServiceScreen, "name": "WdPopup", "type": "ChangeConfigPopup", "visible": 1}
wdPopup_wdCentral_QFrame = {"container": systemSetupScreen_WdPopup_ChangeConfigPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_div_style_line_height_130_This_setting_must_only_be_changed_as_in_structed_by_an_official_SERVICE_BULLETIN_Confirm_changes_are_performed_EXACTLY_as_instructed_Uncorrectly_entered_values_can_expose_users_to_increased_risk_div_QLabel = {"container": wdPopup_wdCentral_QFrame, "text": "<div style=\"line-height:130%\">This setting must only be changed as in-structed by an official SERVICE BULLETIN. Confirm changes are performed EXACTLY as instructed. Uncorrectly entered values can expose users to increased risk.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbIcon_WdIcon_4 = {"container": systemSetupScreen_WdPopup_ChangeConfigPopup, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
systemConfigurationWidget_lbText_QLabel_2 = {"container": qt_tabwidget_stackedwidget_SystemConfigurationWidget_SystemConfigurationWidget, "name": "lbText", "occurrence": 7, "type": "QLabel", "visible": 1}
wdPopup_text_QLabel_2 = {"container": systemSetupScreen_WdPopup_ChangeConfigPopup, "name": "text", "type": "QLabel", "visible": 1}
systemSetupScreen_WdPopup_FiberDatePopup = {"container": systemSetupScreen_ServiceScreen, "name": "WdPopup", "type": "FiberDatePopup", "visible": 1}
wdPopup_lbText_QLabel_5 = {"container": systemSetupScreen_WdPopup_FiberDatePopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
qt_tabwidget_stackedwidget_RfidConfigurationWidget_RfidConfigurationWidget = {"container": systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget, "name": "RfidConfigurationWidget", "type": "RfidConfigurationWidget", "visible": 1}
rfidConfigurationWidget_frBody_QFrame = {"container": qt_tabwidget_stackedwidget_RfidConfigurationWidget_RfidConfigurationWidget, "name": "frBody", "type": "QFrame", "visible": 1}
frBody_text_QLabel = {"container": rfidConfigurationWidget_frBody_QFrame, "name": "text", "type": "QLabel", "visible": 1}
rfidConfigurationWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_RfidConfigurationWidget_RfidConfigurationWidget, "name": "text", "type": "QLabel", "visible": 1}
rfidConfigurationWidget_frBody_QFrame_2 = {"container": qt_tabwidget_stackedwidget_RfidConfigurationWidget_RfidConfigurationWidget, "name": "frBody", "occurrence": 2, "type": "QFrame", "visible": 1}
frBody_text_QLabel_2 = {"container": rfidConfigurationWidget_frBody_QFrame_2, "name": "text", "type": "QLabel", "visible": 1}
rfidConfigurationWidget_text_QLabel_2 = {"container": qt_tabwidget_stackedwidget_RfidConfigurationWidget_RfidConfigurationWidget, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
rfidConfigurationWidget_text_QLabel_3 = {"container": qt_tabwidget_stackedwidget_RfidConfigurationWidget_RfidConfigurationWidget, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
wdToolBar_frRightButtons_QFrame_7 = {"container": systemSetupScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbText_QLabel_4 = {"container": wdToolBar_frRightButtons_QFrame_7, "name": "lbText", "type": "QLabel", "visible": 1}
qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget = {"container": systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget, "name": "SystemSoftwareUpdateWidget", "type": "SystemSoftwareUpdateWidget", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_2 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_3 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 7, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_4 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 9, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_5 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 8, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_6 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 10, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_7 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 12, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_8 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 13, "type": "QLabel", "visible": 1}
systemSoftwareUpdateWidget_text_QLabel_9 = {"container": qt_tabwidget_stackedwidget_SystemSoftwareUpdateWidget_SystemSoftwareUpdateWidget, "name": "text", "occurrence": 14, "type": "QLabel", "visible": 1}
qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget = {"container": systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget, "name": "SystemChecksWidget", "type": "SystemChecksWidget", "visible": 1}
systemChecksWidget_stackedWidget_QStackedWidget = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "stackedWidget", "type": "QStackedWidget", "visible": 1}
stackedWidget_text_QLabel = {"container": systemChecksWidget_stackedWidget_QStackedWidget, "name": "text", "type": "QLabel", "visible": 1}
stackedWidget_lbText_QLabel = {"container": systemChecksWidget_stackedWidget_QStackedWidget, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_2 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
systemChecksWidget_icon_QLabel = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "icon", "occurrence": 2, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_3 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_4 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_5 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 7, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_6 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 8, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_7 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 9, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_8 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 10, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_9 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 11, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_10 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 13, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_11 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 14, "type": "QLabel", "visible": 1}
systemChecksWidget_text_QLabel_12 = {"container": qt_tabwidget_stackedwidget_SystemChecksWidget_SystemChecksWidget, "name": "text", "occurrence": 15, "type": "QLabel", "visible": 1}
frRightButtons_Ethernet_Port_ENABLED_right_WdToolButton = {"container": wdToolBar_frRightButtons_QFrame_7, "name": "Ethernet Port ENABLED_right", "type": "WdToolButton", "visible": 1}

languageSetupScreen_LanguageSetupScreen = {"name": "LanguageSetupScreen", "type": "LanguageSetupScreen", "visible": 1, "window": o_ScreenSwitcher}
languageSetupScreen_WdScrollArea_WdButtonGridView = {"container": languageSetupScreen_LanguageSetupScreen, "name": "WdScrollArea", "type": "WdButtonGridView", "visible": 1}
wdScrollArea_text_QLabel_7 = {"container": languageSetupScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
languageSetupScreen_wdToolBar_WdToolBar = {"container": languageSetupScreen_LanguageSetupScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_8 = {"container": languageSetupScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon_7 = {"container": wdToolBar_frRightButtons_QFrame_8, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdToolBar_frLeftButtons_QFrame_10 = {"container": languageSetupScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_6 = {"container": wdToolBar_frLeftButtons_QFrame_10, "name": "lbText", "type": "QLabel", "visible": 1}
settingsScreen_wdToolBar_WdToolBar = {"container": settingsScreen_SettingsScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_11 = {"container": settingsScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_7 = {"container": wdToolBar_frLeftButtons_QFrame_11, "name": "lbText", "type": "QLabel", "visible": 1}
loginScreen_header_WdTitleBar = {"container": loginScreen_LoginScreen, "name": "header", "type": "WdTitleBar", "visible": 1}
header_text_QLabel = {"container": loginScreen_header_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
numpad_pbMiddleMiddle_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbMiddleMiddle", "type": "NumpadButton", "visible": 1}
frRightButtons_lbText_QLabel_5 = {"container": wdToolBar_frRightButtons_QFrame_8, "name": "lbText", "type": "QLabel", "visible": 1}
numpad_pbMiddleRight_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbMiddleRight", "type": "NumpadButton", "visible": 1}
frLeftButtons_lbIcon_WdIcon_9 = {"container": wdToolBar_frLeftButtons_QFrame_10, "name": "lbIcon", "type": "WdIcon", "visible": 1}
frLeftButtons_lbIcon_WdIcon_10 = {"container": wdToolBar_frLeftButtons_QFrame_11, "name": "lbIcon", "type": "WdIcon", "visible": 1}
numpad_pbTopMiddle_NumpadButton = {"container": inputFrame_numpad_Numpad, "name": "pbTopMiddle", "type": "NumpadButton", "visible": 1}
homeScreen_wdTitleBar_WdTitleBar = {"container": homeScreen_HomeScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_4 = {"container": homeScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
homeScreen_lbPhysician_QLabel = {"container": homeScreen_HomeScreen, "name": "lbPhysician", "type": "QLabel", "visible": 1}
homeScreen_lbProcedure_QLabel = {"container": homeScreen_HomeScreen, "name": "lbProcedure", "type": "QLabel", "visible": 1}
homeScreen_lbText_QLabel_5 = {"container": homeScreen_HomeScreen, "name": "lbText", "occurrence": 5, "type": "QLabel", "visible": 1}
individualPresetScreen_text_QLabel_2 = {"container": individualPresetScreen_IndividualPresetScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
individualPresetScreen_WdScrollArea_WdPhysicianView = {"container": individualPresetScreen_IndividualPresetScreen, "name": "WdScrollArea", "type": "WdPhysicianView", "visible": 1}
wdScrollArea_text_QLabel_8 = {"container": individualPresetScreen_WdScrollArea_WdPhysicianView, "name": "text", "type": "QLabel", "visible": 1}
physicianPresetsScreen_PhysicianPresetsScreen = {"name": "PhysicianPresetsScreen", "type": "PhysicianPresetsScreen", "visible": 1, "window": o_ScreenSwitcher}
physicianPresetsScreen_wdTitleBar_WdTitleBar = {"container": physicianPresetsScreen_PhysicianPresetsScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_5 = {"container": physicianPresetsScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
physicianPresetsScreen_lbSelectPreset_QLabel = {"container": physicianPresetsScreen_PhysicianPresetsScreen, "name": "lbSelectPreset", "type": "QLabel", "visible": 1}
physicianPresetsScreen_wdToolBar_WdToolBar = {"container": physicianPresetsScreen_PhysicianPresetsScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_12 = {"container": physicianPresetsScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_8 = {"container": wdToolBar_frLeftButtons_QFrame_12, "name": "lbText", "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_9 = {"container": wdToolBar_frLeftButtons_QFrame_12, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdToolBar_frRightButtons_QFrame_9 = {"container": physicianPresetsScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbText_QLabel_6 = {"container": wdToolBar_frRightButtons_QFrame_9, "name": "lbText", "type": "QLabel", "visible": 1}
frRightButtons_lbText_QLabel_7 = {"container": wdToolBar_frRightButtons_QFrame_9, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
userPreferensesScreen_UserPreferensesScreen = {"name": "UserPreferensesScreen", "type": "UserPreferensesScreen", "visible": 1, "window": o_ScreenSwitcher}
userPreferensesScreen_TabBarCustom = {"container": userPreferensesScreen_UserPreferensesScreen, "type": "TabBarCustom", "unnamed": 1, "visible": 1}
ajustes_del_sistema_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Ajustes del \nsistema", "type": "TabItem"}
haz_de_orientaci_n_predeterminado_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Haz de orientación \npredeterminado", "type": "TabItem"}
ajustes_del_tono_de_emisi_n_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Ajustes del tono \nde emisión", "type": "TabItem"}
userPreferensesScreen_qt_tabwidget_stackedwidget_QStackedWidget = {"container": userPreferensesScreen_UserPreferensesScreen, "name": "qt_tabwidget_stackedwidget", "type": "QStackedWidget", "visible": 1}
qt_tabwidget_stackedwidget_UserSettingsWidget_UserSettingsWidget = {"container": userPreferensesScreen_qt_tabwidget_stackedwidget_QStackedWidget, "name": "UserSettingsWidget", "type": "UserSettingsWidget", "visible": 1}
userSettingsWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_UserSettingsWidget_UserSettingsWidget, "name": "text", "type": "QLabel", "visible": 1}
userSettingsWidget_text_QLabel_2 = {"container": qt_tabwidget_stackedwidget_UserSettingsWidget_UserSettingsWidget, "name": "text", "occurrence": 2, "type": "QLabel", "visible": 1}
userSettingsWidget_text_QLabel_3 = {"container": qt_tabwidget_stackedwidget_UserSettingsWidget_UserSettingsWidget, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
userSettingsWidget_sbScreenClickButtons_WdRadioButtons = {"container": qt_tabwidget_stackedwidget_UserSettingsWidget_UserSettingsWidget, "name": "sbScreenClickButtons", "type": "WdRadioButtons", "visible": 1}
sbScreenClickButtons_lbText_QLabel = {"container": userSettingsWidget_sbScreenClickButtons_WdRadioButtons, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
sbScreenClickButtons_lbText_QLabel_2 = {"container": userSettingsWidget_sbScreenClickButtons_WdRadioButtons, "name": "lbText", "type": "QLabel", "visible": 1}
userPreferensesScreen_wdToolBar_WdToolBar = {"container": userPreferensesScreen_UserPreferensesScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_10 = {"container": userPreferensesScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbText_QLabel_8 = {"container": wdToolBar_frRightButtons_QFrame_10, "name": "lbText", "type": "QLabel", "visible": 1}
wdToolBar_frLeftButtons_QFrame_13 = {"container": userPreferensesScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_10 = {"container": wdToolBar_frLeftButtons_QFrame_13, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_11 = {"container": wdToolBar_frLeftButtons_QFrame_13, "name": "lbText", "type": "QLabel", "visible": 1}
userPreferensesScreen_wdTabWidget_WdTabWidget = {"container": userPreferensesScreen_UserPreferensesScreen, "name": "wdTabWidget", "type": "WdTabWidget", "visible": 1}
qt_tabwidget_stackedwidget_AimingBeamSettingsWidget_AimingBeamSettingsWidget = {"container": userPreferensesScreen_qt_tabwidget_stackedwidget_QStackedWidget, "name": "AimingBeamSettingsWidget", "type": "AimingBeamSettingsWidget", "visible": 1}
aimingBeamSettingsWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_AimingBeamSettingsWidget_AimingBeamSettingsWidget, "name": "text", "type": "QLabel", "visible": 1}
aimingBeamSettingsWidget_wdRadioButtons_WdRadioButtons = {"container": qt_tabwidget_stackedwidget_AimingBeamSettingsWidget_AimingBeamSettingsWidget, "name": "wdRadioButtons", "type": "WdRadioButtons", "visible": 1}
wdRadioButtons_lbText_QLabel = {"container": aimingBeamSettingsWidget_wdRadioButtons_WdRadioButtons, "name": "lbText", "type": "QLabel", "visible": 1}
wdRadioButtons_lbText_QLabel_2 = {"container": aimingBeamSettingsWidget_wdRadioButtons_WdRadioButtons, "name": "lbText", "occurrence": 3, "type": "QLabel", "visible": 1}
wdRadioButtons_lbText_QLabel_3 = {"container": aimingBeamSettingsWidget_wdRadioButtons_WdRadioButtons, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget = {"container": userPreferensesScreen_qt_tabwidget_stackedwidget_QStackedWidget, "name": "EmissionToneSettingsWidget", "type": "EmissionToneSettingsWidget", "visible": 1}
emissionToneSettingsWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_wdLeftToneButtons_WdRadioButtons = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "wdLeftToneButtons", "type": "WdRadioButtons", "visible": 1}
wdLeftToneButtons_lbText_QLabel = {"container": emissionToneSettingsWidget_wdLeftToneButtons_WdRadioButtons, "name": "lbText", "type": "QLabel", "visible": 1}
wdLeftToneButtons_lbText_QLabel_2 = {"container": emissionToneSettingsWidget_wdLeftToneButtons_WdRadioButtons, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_text_QLabel_2 = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_text_QLabel_3 = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_text_QLabel_4 = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_wdRightToneButtons_WdRadioButtons = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "wdRightToneButtons", "type": "WdRadioButtons", "visible": 1}
wdRightToneButtons_lbText_QLabel = {"container": emissionToneSettingsWidget_wdRightToneButtons_WdRadioButtons, "name": "lbText", "type": "QLabel", "visible": 1}
wdRightToneButtons_lbText_QLabel_2 = {"container": emissionToneSettingsWidget_wdRightToneButtons_WdRadioButtons, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_text_QLabel_5 = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "occurrence": 7, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_text_QLabel_6 = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "occurrence": 8, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_text_QLabel_7 = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "occurrence": 2, "type": "QLabel", "visible": 1}
emissionToneSettingsWidget_text_QLabel_8 = {"container": qt_tabwidget_stackedwidget_EmissionToneSettingsWidget_EmissionToneSettingsWidget, "name": "text", "type": "QLabel", "visible": 1}
frRightButtons_lbIcon_WdIcon_8 = {"container": wdToolBar_frRightButtons_QFrame_10, "name": "lbIcon", "type": "WdIcon", "visible": 1}
userPreferensesScreen_WdPopup_WdPopup = {"container": userPreferensesScreen_UserPreferensesScreen, "name": "WdPopup", "type": "WdPopup", "visible": 1}
wdPopup_text_QLabel_3 = {"container": userPreferensesScreen_WdPopup_WdPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_wdCentral_QFrame_2 = {"container": userPreferensesScreen_WdPopup_WdPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_div_style_line_height_130_Se_restablecer_n_los_valores_predeterminados_de_la_configuraci_n_del_sistema_Desea_continuar_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Se restablecerán los valores predeterminados de la configuración del sistema. ¿Desea continuar?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_6 = {"container": userPreferensesScreen_WdPopup_WdPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdCentral_div_style_line_height_130_Se_restablecer_n_los_valores_predeterminados_del_haz_de_orientaci_n_Desea_continuar_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Se restablecerán los valores predeterminados del haz de orientación. ¿Desea continuar?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_7 = {"container": userPreferensesScreen_WdPopup_WdPopup, "name": "lbText", "type": "QLabel", "visible": 1}
wdPopup_lbTitle_WdLabel = {"container": userPreferensesScreen_WdPopup_WdPopup, "name": "lbTitle", "type": "WdLabel", "visible": 1}
wdCentral_div_style_line_height_130_Se_restablecer_n_los_valores_predeterminados_de_la_configuraci_n_del_tono_de_emisi_n_Desea_continuar_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Se restablecerán los valores predeterminados de la configuración del tono de emisión. ¿Desea continuar?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
frRightButtons_lbIcon_WdIcon_9 = {"container": wdToolBar_frRightButtons_QFrame_9, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
presetEditScreen_wdTitleBar_WdTitleBar = {"container": presetEditScreen_PresetEditScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_6 = {"container": presetEditScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
presetEditScreen_text_QLabel = {"container": presetEditScreen_PresetEditScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
presetEditScreen_text_QLabel_2 = {"container": presetEditScreen_PresetEditScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
frRightButtons_lbText_QLabel_9 = {"container": wdToolBar_frRightButtons_QFrame_4, "name": "lbText", "occurrence": 3, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_12 = {"container": wdToolBar_frLeftButtons_QFrame_5, "name": "lbText", "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_13 = {"container": wdToolBar_frLeftButtons_QFrame_5, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_5 = {"container": individualPresetScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "type": "WdLabel", "visible": 1}
presetPedalScreen_text_QLabel = {"container": presetPedalScreen_PresetPedalScreen, "name": "text", "occurrence": 8, "type": "QLabel", "visible": 1}
presetPedalScreen_lbUnit_QLabel = {"container": presetPedalScreen_PresetPedalScreen, "name": "lbUnit", "type": "QLabel", "visible": 1}
presetPedalScreen_lbText_QLabel = {"container": presetPedalScreen_PresetPedalScreen, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frRightButtons_lbText_QLabel_10 = {"container": wdToolBar_frRightButtons_QFrame_5, "name": "lbText", "type": "QLabel", "visible": 1}
presetPedalScreen_lbText_QLabel_2 = {"container": presetPedalScreen_PresetPedalScreen, "name": "lbText", "occurrence": 3, "type": "QLabel", "visible": 1}
presetPedalScreen_wdTitleBar_WdTitleBar = {"container": presetPedalScreen_PresetPedalScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_7 = {"container": presetPedalScreen_wdTitleBar_WdTitleBar, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_14 = {"container": wdToolBar_frLeftButtons_QFrame_4, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_15 = {"container": wdToolBar_frLeftButtons_QFrame_4, "name": "lbText", "type": "QLabel", "visible": 1}
presetPedalScreen_lbText_QLabel_3 = {"container": presetPedalScreen_PresetPedalScreen, "name": "lbText", "type": "QLabel", "visible": 1}
wdTitleBar_text_QLabel_8 = {"container": presetPedalScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
summaryPresetScreen_wdTitleBar_WdTitleBar = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_9 = {"container": summaryPresetScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
wdTitleBar_text_QLabel_10 = {"container": summaryPresetScreen_wdTitleBar_WdTitleBar, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
summaryPresetScreen_pbPresetName_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "pbPresetName", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPedalSide_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPedalSide", "type": "QLabel", "visible": 1}
summaryPresetScreen_text_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPedalSide_QLabel_2 = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPedalSide", "occurrence": 2, "type": "QLabel", "visible": 1}
summaryPresetScreen_text_QLabel_2 = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPulseMode_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPulseMode", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbFreq_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbFreq", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPower_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPower", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbFreqUnit_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbFreqUnit", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPowerUnit_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPowerUnit", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPulseEnergy_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPulseEnergy", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbEnergyUnit_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbEnergyUnit", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPeakPower_QLabel = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPeakPower", "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPulseMode_QLabel_2 = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPulseMode", "occurrence": 2, "type": "QLabel", "visible": 1}
summaryPresetScreen_lbFreq_QLabel_2 = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbFreq", "occurrence": 2, "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPulseEnergy_QLabel_2 = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPulseEnergy", "occurrence": 2, "type": "QLabel", "visible": 1}
summaryPresetScreen_lbPower_QLabel_2 = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "lbPower", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_16 = {"container": wdToolBar_frLeftButtons_QFrame_3, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_17 = {"container": wdToolBar_frLeftButtons_QFrame_3, "name": "lbText", "type": "QLabel", "visible": 1}
homeScreen_lbIcon_WdIcon_5 = {"container": homeScreen_HomeScreen, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
wdTitleBar_text_QLabel_11 = {"container": treatmentScreen_wdTitleBar_WdTitleBar, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
treatmentScreen_text_QLabel = {"container": treatmentScreen_TreatmentScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
treatmentScreen_text_QLabel_2 = {"container": treatmentScreen_TreatmentScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
treatmentScreen_PulseModeWidget_PulseModeWidget = {"container": treatmentScreen_TreatmentScreen, "name": "PulseModeWidget", "type": "PulseModeWidget", "visible": 1}
pulseModeWidget_text_QLabel = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
treatmentScreen_totalEnergy_QLabel = {"container": treatmentScreen_TreatmentScreen, "name": "totalEnergy", "type": "QLabel", "visible": 1}
treatmentScreen_totalLaserTime_QLabel = {"container": treatmentScreen_TreatmentScreen, "name": "totalLaserTime", "type": "QLabel", "visible": 1}
treatmentScreen_lbText_QLabel_2 = {"container": treatmentScreen_TreatmentScreen, "name": "lbText", "occurrence": 8, "type": "QLabel", "visible": 1}
treatmentScreen_lbText_QLabel_3 = {"container": treatmentScreen_TreatmentScreen, "name": "lbText", "occurrence": 7, "type": "QLabel", "visible": 1}
treatmentScreen_text_QLabel_3 = {"container": treatmentScreen_TreatmentScreen, "name": "text", "occurrence": 12, "type": "QLabel", "visible": 1}
treatmentScreen_text_QLabel_4 = {"container": treatmentScreen_TreatmentScreen, "name": "text", "occurrence": 11, "type": "QLabel", "visible": 1}
treatmentScreen_Standby_WdPushButton = {"container": treatmentScreen_TreatmentScreen, "name": "Standby", "type": "WdPushButton", "visible": 1}
treatmentScreen_Ready_WdPushButton = {"container": treatmentScreen_TreatmentScreen, "name": "Ready", "type": "WdPushButton", "visible": 1}
treatmentScreen_PulseModeWidget_PulseModeWidget_2 = {"container": treatmentScreen_TreatmentScreen, "name": "PulseModeWidget", "occurrence": 2, "type": "PulseModeWidget", "visible": 1}
pulseModeWidget_lbText_QLabel = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "lbText", "type": "QLabel", "visible": 1}
pulseModeWidget_lbText_QLabel_2 = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
pulseModeWidget_text_QLabel_2 = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
pulseModeWidget_lbText_QLabel_3 = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget, "name": "lbText", "type": "QLabel", "visible": 1}
pulseModeWidget_lbText_QLabel_4 = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
treatmentScreen_emuLeftButton_QToolButton = {"container": treatmentScreen_TreatmentScreen, "name": "emuLeftButton", "type": "QToolButton", "visible": 1}
treatmentScreen_emuRightButton_QToolButton = {"container": treatmentScreen_TreatmentScreen, "name": "emuRightButton", "type": "QToolButton", "visible": 1}
pulseModeWidget_lbIcon_WdIcon = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdPopup_ModeSelectionPopup = {"name": "WdPopup", "type": "ModeSelectionPopup", "visible": 1, "window": o_ScreenSwitcher}
wdPopup_text_QLabel_4 = {"container": wdPopup_ModeSelectionPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_wdCentral_QFrame_3 = {"container": wdPopup_ModeSelectionPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_lbText_QLabel = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbText", "type": "QLabel", "visible": 1}
wdCentral_titleLabel_QLabel = {"container": wdPopup_wdCentral_QFrame_3, "name": "titleLabel", "type": "QLabel", "visible": 1}
wdCentral_descriptionLabel_QLabel = {"container": wdPopup_wdCentral_QFrame_3, "name": "descriptionLabel", "type": "QLabel", "visible": 1}
wdCentral_lbIcon_WdIcon = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
wdPopup_lbText_QLabel_8 = {"container": wdPopup_ModeSelectionPopup, "name": "lbText", "occurrence": 9, "type": "QLabel", "visible": 1}
wdPopup_lbText_QLabel_9 = {"container": wdPopup_ModeSelectionPopup, "name": "lbText", "occurrence": 8, "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_2 = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbText", "occurrence": 3, "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_3 = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbText", "occurrence": 4, "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_4 = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbText", "occurrence": 7, "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_5 = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbText", "occurrence": 6, "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_6 = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbText", "occurrence": 5, "type": "QLabel", "visible": 1}
pulseModeWidget_wdBottom_QWidget = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "wdBottom", "type": "QWidget", "visible": 1}
wdCentral_lbText_QLabel_7 = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
factoryPresetSelectionScreen_wdTitleBar_WdTitleBar = {"container": factoryPresetSelectionScreen_FactoryPresetSelectionScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_12 = {"container": factoryPresetSelectionScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
factoryPresetSelectionScreen_text_QLabel_2 = {"container": factoryPresetSelectionScreen_FactoryPresetSelectionScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
settingsScreen_text_QLabel = {"container": settingsScreen_SettingsScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
physicianEditScreen_wdTitleBar_WdTitleBar = {"container": physicianEditScreen_PhysicianEditScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_13 = {"container": physicianEditScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
physicianEditScreen_text_QLabel = {"container": physicianEditScreen_PhysicianEditScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
physicianEditScreen_text_QLabel_2 = {"container": physicianEditScreen_PhysicianEditScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
physicianEditScreen_WdScrollArea_WdPhysicianView = {"container": physicianEditScreen_PhysicianEditScreen, "name": "WdScrollArea", "type": "WdPhysicianView", "visible": 1}
wdScrollArea_text_QLabel_9 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "text", "type": "QLabel", "visible": 1}
wirelessPedalPairingScreen_WirelessPedalPairingScreen = {"name": "WirelessPedalPairingScreen", "type": "WirelessPedalPairingScreen", "visible": 1, "window": o_ScreenSwitcher}
wirelessPedalPairingScreen_wdTitleBar_WdTitleBar = {"container": wirelessPedalPairingScreen_WirelessPedalPairingScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_14 = {"container": wirelessPedalPairingScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
wirelessPedalPairingScreen_lbStepInstructionText_QLabel = {"container": wirelessPedalPairingScreen_WirelessPedalPairingScreen, "name": "lbStepInstructionText", "type": "QLabel", "visible": 1}
wirelessPedalPairingScreen_pbContinue_QToolButton = {"container": wirelessPedalPairingScreen_WirelessPedalPairingScreen, "name": "pbContinue", "type": "QToolButton", "visible": 1}
wirelessPedalPairingScreen_wdToolBar_WdToolBar = {"container": wirelessPedalPairingScreen_WirelessPedalPairingScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_14 = {"container": wirelessPedalPairingScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_18 = {"container": wdToolBar_frLeftButtons_QFrame_14, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_19 = {"container": wdToolBar_frLeftButtons_QFrame_14, "name": "lbText", "type": "QLabel", "visible": 1}
frRightButtons_wdBottom_QWidget_2 = {"container": wdToolBar_frRightButtons_QFrame_3, "name": "wdBottom", "type": "QWidget", "visible": 1}
frLeftButtons_lbIcon_WdIcon_11 = {"container": wdToolBar_frLeftButtons_QFrame_14, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
pulseModeWidget_wdPulseEnergyPickerWheel_WdPickerWheel = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget, "name": "wdPulseEnergyPickerWheel", "type": "WdPickerWheel", "visible": 1}
wdPulseEnergyPickerWheel_btIncrease_WdPushButton = {"container": pulseModeWidget_wdPulseEnergyPickerWheel_WdPickerWheel, "name": "btIncrease", "type": "WdPushButton", "visible": 1}
wdPopup_AimingBeamPopup = {"name": "WdPopup", "type": "AimingBeamPopup", "visible": 1, "window": o_ScreenSwitcher}
wdPopup_wdCentral_QFrame_4 = {"container": wdPopup_AimingBeamPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_wdRadioButtons_WdRadioButtons = {"container": wdPopup_wdCentral_QFrame_4, "name": "wdRadioButtons", "type": "WdRadioButtons", "visible": 1}
wdRadioButtons_lbText_QLabel_4 = {"container": wdCentral_wdRadioButtons_WdRadioButtons, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdPopup_lbIcon_WdIcon_5 = {"container": wdPopup_AimingBeamPopup, "name": "lbIcon", "occurrence": 5, "type": "WdIcon", "visible": 1}
wdPopup_AimingBeamVerificationPopup = {"name": "WdPopup", "type": "AimingBeamVerificationPopup", "visible": 1, "window": o_ScreenSwitcher}
wdPopup_lbText_QLabel_10 = {"container": wdPopup_AimingBeamVerificationPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
pulseModeWidget_wdFrequencyPickerWheel_WdPickerWheel = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget, "name": "wdFrequencyPickerWheel", "type": "WdPickerWheel", "visible": 1}
wdFrequencyPickerWheel_btIncrease_WdPushButton = {"container": pulseModeWidget_wdFrequencyPickerWheel_WdPickerWheel, "name": "btIncrease", "type": "WdPushButton", "visible": 1}
savePresetScreen_SavePresetScreen = {"name": "SavePresetScreen", "type": "SavePresetScreen", "visible": 1, "window": o_ScreenSwitcher}
savePresetScreen_wdToolBar_WdToolBar = {"container": savePresetScreen_SavePresetScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_11 = {"container": savePresetScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbText_QLabel_11 = {"container": wdToolBar_frRightButtons_QFrame_11, "name": "lbText", "type": "QLabel", "visible": 1}
pulseModeWidget_btPulseMode_PulseModeButton = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "btPulseMode", "type": "PulseModeButton", "visible": 1}
treatmentScreen_lbIcon_WdIcon_2 = {"container": treatmentScreen_TreatmentScreen, "name": "lbIcon", "occurrence": 8, "type": "WdIcon", "visible": 1}
wdRadioButtons_lbText_QLabel_5 = {"container": wdCentral_wdRadioButtons_WdRadioButtons, "name": "lbText", "occurrence": 3, "type": "QLabel", "visible": 1}
wdPopup_text_QLabel_5 = {"container": wdPopup_AimingBeamVerificationPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_wdCentral_QFrame_5 = {"container": wdPopup_AimingBeamVerificationPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_div_style_line_height_130_Confirme_que_desea_apagar_el_luz_de_enfoque_div_QLabel = {"container": wdPopup_wdCentral_QFrame_5, "text": "<div style=\"line-height:130%\">Confirme que desea apagar el luz de enfoque</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_11 = {"container": wdPopup_AimingBeamVerificationPopup, "name": "lbText", "type": "QLabel", "visible": 1}
userEventLogsScreen_UserEventLogsScreen = {"name": "UserEventLogsScreen", "type": "UserEventLogsScreen", "visible": 1, "window": o_ScreenSwitcher}
userEventLogsScreen_wdToolBar_WdToolBar = {"container": userEventLogsScreen_UserEventLogsScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_12 = {"container": userEventLogsScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbIcon_WdIcon_10 = {"container": wdToolBar_frRightButtons_QFrame_12, "name": "lbIcon", "type": "WdIcon", "visible": 1}
userEventLogsScreen_WdPopup_WdPopup = {"container": userEventLogsScreen_UserEventLogsScreen, "name": "WdPopup", "type": "WdPopup", "visible": 1}
wdPopup_lbText_QLabel_12 = {"container": userEventLogsScreen_WdPopup_WdPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdPopup_text_QLabel_6 = {"container": userEventLogsScreen_WdPopup_WdPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_wdCentral_QFrame_6 = {"container": userEventLogsScreen_WdPopup_WdPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_div_style_line_height_130_Error_al_exportar_Confirme_que_el_USB_est_insertado_en_el_sistema_div_QLabel = {"container": wdPopup_wdCentral_QFrame_6, "text": "<div style=\"line-height:130%\">Error al exportar. Confirme que el USB esté insertado en el sistema.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_13 = {"container": userEventLogsScreen_WdPopup_WdPopup, "name": "lbText", "type": "QLabel", "visible": 1}
wdCentral_div_style_line_height_130_Conecte_memoria_USB_y_pulse_ACEPTAR_div_QLabel = {"container": wdPopup_wdCentral_QFrame_6, "text": "<div style=\"line-height:130%\">Conecte memoria USB y pulse ACEPTAR.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
treatmentLogScreen_TreatmentLogScreen = {"name": "TreatmentLogScreen", "type": "TreatmentLogScreen", "visible": 1, "window": o_ScreenSwitcher}
treatmentLogScreen_wdTitleBar_WdTitleBar = {"container": treatmentLogScreen_TreatmentLogScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_15 = {"container": treatmentLogScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
treatmentLogScreen_frLogsTable_QFrame = {"container": treatmentLogScreen_TreatmentLogScreen, "name": "frLogsTable", "type": "QFrame", "visible": 1}
frLogsTable_wdLogView_WdLogView = {"container": treatmentLogScreen_frLogsTable_QFrame, "name": "wdLogView", "type": "WdLogView", "visible": 1}
wdLogView_tvLog_QTableView = {"container": frLogsTable_wdLogView_WdLogView, "name": "tvLog", "type": "QTableView", "visible": 1}
tvLog_QHeaderView = {"container": wdLogView_tvLog_QTableView, "orientation": 1, "type": "QHeaderView", "unnamed": 1, "visible": 1}
fecha_Hora_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Fecha,\nHora", "type": "HeaderViewItem", "visible": True}
n_mero_de_serie_de_la_fibra_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Número de serie\n de la fibra:", "type": "HeaderViewItem", "visible": True}
tama_o_de_La_fibra_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Tamaño de\nLa fibra", "type": "HeaderViewItem", "visible": True}
uso_De_Fibra_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Uso De\nFibra", "type": "HeaderViewItem", "visible": True}
tiempo_total_del_l_ser_mm_ss_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Tiempo total del láser\n mm:ss", "type": "HeaderViewItem", "visible": True}
pulsos_totales_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Pulsos\n totales", "type": "HeaderViewItem", "visible": True}
energ_a_total_kJ_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Energía total\n kJ", "type": "HeaderViewItem", "visible": True}
tvLog_QScrollBar = {"container": wdLogView_tvLog_QTableView, "type": "QScrollBar", "unnamed": 1, "visible": 1}
modo_de_pulso_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Modo de pulso", "type": "HeaderViewItem", "visible": True}
potencia_W_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Potencia\n W", "type": "HeaderViewItem", "visible": True}
frecuencia_Hz_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Frecuencia\n Hz", "type": "HeaderViewItem", "visible": True}
potencia_m_xima_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Potencia máxima", "type": "HeaderViewItem", "visible": True}
treatmentLogScreen_wdToolBar_WdToolBar = {"container": treatmentLogScreen_TreatmentLogScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frRightButtons_QFrame_13 = {"container": treatmentLogScreen_wdToolBar_WdToolBar, "name": "frRightButtons", "type": "QFrame", "visible": 1}
frRightButtons_lbText_QLabel_12 = {"container": wdToolBar_frRightButtons_QFrame_13, "name": "lbText", "type": "QLabel", "visible": 1}
wdToolBar_frLeftButtons_QFrame_15 = {"container": treatmentLogScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_20 = {"container": wdToolBar_frLeftButtons_QFrame_15, "name": "lbText", "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_21 = {"container": wdToolBar_frLeftButtons_QFrame_15, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
systemSetupScreen_TabBarCustom_2 = {"container": systemSetupScreen_SystemSetupScreen, "type": "TabBarCustom", "unnamed": 1, "visible": 1}
cambiar_clave_de_acceso_TabItem = {"container": systemSetupScreen_TabBarCustom_2, "text": "Cambiar clave de \nacceso", "type": "TabItem"}
systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget_2 = {"container": systemSetupScreen_SystemSetupScreen, "name": "qt_tabwidget_stackedwidget", "type": "QStackedWidget", "visible": 1}
qt_tabwidget_stackedwidget_ChangePasscodeWidget_ChangePasscodeWidget = {"container": systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget_2, "name": "ChangePasscodeWidget", "type": "ChangePasscodeWidget", "visible": 1}
changePasscodeWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_ChangePasscodeWidget_ChangePasscodeWidget, "name": "text", "type": "QLabel", "visible": 1}
changePasscodeWidget_text_QLabel_2 = {"container": qt_tabwidget_stackedwidget_ChangePasscodeWidget_ChangePasscodeWidget, "name": "text", "occurrence": 2, "type": "QLabel", "visible": 1}
systemSetupScreen_wdToolBar_WdToolBar_2 = {"container": systemSetupScreen_SystemSetupScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_16 = {"container": systemSetupScreen_wdToolBar_WdToolBar_2, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_22 = {"container": wdToolBar_frLeftButtons_QFrame_16, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_23 = {"container": wdToolBar_frLeftButtons_QFrame_16, "name": "lbText", "type": "QLabel", "visible": 1}
importar_Exportar_TabItem = {"container": systemSetupScreen_TabBarCustom_2, "text": "Importar / \nExportar", "type": "TabItem"}
qt_tabwidget_stackedwidget_ImportExportSettingsWidget_ImportExportSettingsWidget = {"container": systemSetupScreen_qt_tabwidget_stackedwidget_QStackedWidget_2, "name": "ImportExportSettingsWidget", "type": "ImportExportSettingsWidget", "visible": 1}
importExportSettingsWidget_text_QLabel = {"container": qt_tabwidget_stackedwidget_ImportExportSettingsWidget_ImportExportSettingsWidget, "name": "text", "type": "QLabel", "visible": 1}
importExportSettingsWidget_lbText_QLabel = {"container": qt_tabwidget_stackedwidget_ImportExportSettingsWidget_ImportExportSettingsWidget, "name": "lbText", "type": "QLabel", "visible": 1}
importExportSettingsWidget_lbText_QLabel_2 = {"container": qt_tabwidget_stackedwidget_ImportExportSettingsWidget_ImportExportSettingsWidget, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
systemSetupScreen_wdTitleBar_WdTitleBar_2 = {"container": systemSetupScreen_SystemSetupScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_16 = {"container": systemSetupScreen_wdTitleBar_WdTitleBar_2, "name": "text", "type": "QLabel", "visible": 1}
resetCountersScreen_ResetCountersScreen = {"name": "ResetCountersScreen", "type": "ResetCountersScreen", "visible": 1, "window": o_ScreenSwitcher}
resetCountersScreen_wdTitleBar_WdTitleBar = {"container": resetCountersScreen_ResetCountersScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_17 = {"container": resetCountersScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
resetCountersScreen_text_QLabel = {"container": resetCountersScreen_ResetCountersScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
resetCountersScreen_text_QLabel_2 = {"container": resetCountersScreen_ResetCountersScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
resetCountersScreen_text_QLabel_3 = {"container": resetCountersScreen_ResetCountersScreen, "name": "text", "occurrence": 7, "type": "QLabel", "visible": 1}
resetCountersScreen_lbText_QLabel = {"container": resetCountersScreen_ResetCountersScreen, "name": "lbText", "type": "QLabel", "visible": 1}
resetCountersScreen_wdToolBar_WdToolBar = {"container": resetCountersScreen_ResetCountersScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_17 = {"container": resetCountersScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_24 = {"container": wdToolBar_frLeftButtons_QFrame_17, "name": "lbText", "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_25 = {"container": wdToolBar_frLeftButtons_QFrame_17, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
languageSetupScreen_wdTitleBar_WdTitleBar = {"container": languageSetupScreen_LanguageSetupScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_18 = {"container": languageSetupScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
languageSetupScreen_text_QLabel = {"container": languageSetupScreen_LanguageSetupScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_10 = {"container": languageSetupScreen_WdScrollArea_WdButtonGridView, "name": "text", "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_11 = {"container": languageSetupScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_12 = {"container": languageSetupScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 2, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_13 = {"container": languageSetupScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_14 = {"container": languageSetupScreen_WdScrollArea_WdButtonGridView, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
wdScrollArea_btDownArrow_WdPushButton_2 = {"container": languageSetupScreen_WdScrollArea_WdButtonGridView, "name": "btDownArrow", "type": "WdPushButton", "visible": 1}
wdToolBar_frLeftButtons_QFrame_18 = {"container": loginScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_26 = {"container": wdToolBar_frLeftButtons_QFrame_18, "name": "lbText", "type": "QLabel", "visible": 1}
softwareVersionScreen_SoftwareVersionScreen = {"name": "SoftwareVersionScreen", "type": "SoftwareVersionScreen", "visible": 1, "window": o_ScreenSwitcher}
softwareVersionScreen_wdTitleBar_WdTitleBar = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_19 = {"container": softwareVersionScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_2 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_3 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_4 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 8, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_5 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 10, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_6 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 12, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_7 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 14, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_8 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 16, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_9 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 18, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_10 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 20, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_11 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 22, "type": "QLabel", "visible": 1}
softwareVersionScreen_text_QLabel_12 = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "text", "occurrence": 24, "type": "QLabel", "visible": 1}
softwareVersionScreen_wdToolBar_WdToolBar = {"container": softwareVersionScreen_SoftwareVersionScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_19 = {"container": softwareVersionScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_27 = {"container": wdToolBar_frLeftButtons_QFrame_19, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_28 = {"container": wdToolBar_frLeftButtons_QFrame_19, "name": "lbText", "type": "QLabel", "visible": 1}
fiberInfoScreen_FiberInfoScreen = {"name": "FiberInfoScreen", "type": "FiberInfoScreen", "visible": 1, "window": o_ScreenSwitcher}
fiberInfoScreen_wdTitleBar_WdTitleBar = {"container": fiberInfoScreen_FiberInfoScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_20 = {"container": fiberInfoScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
fiberInfoScreen_lbTitle_QLabel = {"container": fiberInfoScreen_FiberInfoScreen, "name": "lbTitle", "type": "QLabel", "visible": 1}
fiberInfoScreen_text_QLabel = {"container": fiberInfoScreen_FiberInfoScreen, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
fiberInfoScreen_text_QLabel_2 = {"container": fiberInfoScreen_FiberInfoScreen, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
fiberInfoScreen_text_QLabel_3 = {"container": fiberInfoScreen_FiberInfoScreen, "name": "text", "occurrence": 7, "type": "QLabel", "visible": 1}
fiberInfoScreen_text_QLabel_4 = {"container": fiberInfoScreen_FiberInfoScreen, "name": "text", "occurrence": 8, "type": "QLabel", "visible": 1}
fiberInfoScreen_text_QLabel_5 = {"container": fiberInfoScreen_FiberInfoScreen, "name": "text", "occurrence": 10, "type": "QLabel", "visible": 1}
fiberInfoScreen_wdToolBar_WdToolBar = {"container": fiberInfoScreen_FiberInfoScreen, "name": "wdToolBar", "type": "WdToolBar", "visible": 1}
wdToolBar_frLeftButtons_QFrame_20 = {"container": fiberInfoScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_29 = {"container": wdToolBar_frLeftButtons_QFrame_20, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_30 = {"container": wdToolBar_frLeftButtons_QFrame_20, "name": "lbText", "type": "QLabel", "visible": 1}
userEventLogsScreen_wdTitleBar_WdTitleBar = {"container": userEventLogsScreen_UserEventLogsScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_21 = {"container": userEventLogsScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
userEventLogsScreen_wdLogView_WdLogView = {"container": userEventLogsScreen_UserEventLogsScreen, "name": "wdLogView", "type": "WdLogView", "visible": 1}
wdLogView_tvLog_QTableView_2 = {"container": userEventLogsScreen_wdLogView_WdLogView, "name": "tvLog", "type": "QTableView", "visible": 1}
tvLog_QHeaderView_2 = {"container": wdLogView_tvLog_QTableView_2, "orientation": 1, "type": "QHeaderView", "unnamed": 1, "visible": 1}
fecha_Hora_HeaderViewItem_2 = {"container": tvLog_QHeaderView_2, "text": "Fecha,\nHora", "type": "HeaderViewItem", "visible": True}
c_digo_de_Error_HeaderViewItem = {"container": tvLog_QHeaderView_2, "text": "Código de\nError", "type": "HeaderViewItem", "visible": True}
descripci_n_del_error_HeaderViewItem = {"container": tvLog_QHeaderView_2, "text": "Descripción del error", "type": "HeaderViewItem", "visible": True}
frRightButtons_lbText_QLabel_13 = {"container": wdToolBar_frRightButtons_QFrame_12, "name": "lbText", "type": "QLabel", "visible": 1}
wdToolBar_frLeftButtons_QFrame_21 = {"container": userEventLogsScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbText_QLabel_31 = {"container": wdToolBar_frLeftButtons_QFrame_21, "name": "lbText", "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_32 = {"container": wdToolBar_frLeftButtons_QFrame_21, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}

wdPopup_text_QLabel_7 = {"container": wdPopup_GenericPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_wdCentral_QFrame_7 = {"container": wdPopup_GenericPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_div_style_line_height_130_El_nombre_no_est_especificado_elija_un_nombre_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">El nombre no está especificado, elija un nombre.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdScrollArea_text_QLabel_15 = {"container": physicianToEditPresetScreen_WdScrollArea_WdPhysicianView, "name": "text", "type": "QLabel", "visible": 1}
summaryPresetScreen_WdPopup_TreatmentTypeSelectionPopup = {"container": summaryPresetScreen_SummaryPresetScreen, "name": "WdPopup", "type": "TreatmentTypeSelectionPopup", "visible": 1}
wdPopup_text_QLabel_8 = {"container": summaryPresetScreen_WdPopup_TreatmentTypeSelectionPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_wdCentral_QFrame_8 = {"container": summaryPresetScreen_WdPopup_TreatmentTypeSelectionPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_lbText_QLabel_8 = {"container": wdPopup_wdCentral_QFrame_8, "name": "lbText", "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_9 = {"container": wdPopup_wdCentral_QFrame_8, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_10 = {"container": wdPopup_wdCentral_QFrame_8, "name": "lbText", "occurrence": 3, "type": "QLabel", "visible": 1}
wdCentral_lbText_QLabel_11 = {"container": wdPopup_wdCentral_QFrame_8, "name": "lbText", "occurrence": 4, "type": "QLabel", "visible": 1}
wdPopup_lbText_QLabel_14 = {"container": summaryPresetScreen_WdPopup_TreatmentTypeSelectionPopup, "name": "lbText", "occurrence": 5, "type": "QLabel", "visible": 1}
wdPopup_lbText_QLabel_15 = {"container": summaryPresetScreen_WdPopup_TreatmentTypeSelectionPopup, "name": "lbText", "occurrence": 6, "type": "QLabel", "visible": 1}
wdCentral_div_style_line_height_130_Introduzca_un_nombre_del_preajuste_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Introduzca un nombre del preajuste.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
keyboardPopup_a_KeyButton_2 = {"aboveWidget": keyboardPopup_a_KeyButton, "container": keyboardPopup_KeyboardPopup, "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_D_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "D", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_f_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "f", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_l_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "l", "type": "KeyButton", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_El_nombre_introducido_ya_existe_elija_otro_nombre_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">El nombre introducido ya existe, elija otro nombre.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdScrollArea_lbText_WdLabel_6 = {"container": physicianToEditPresetScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "type": "WdLabel", "visible": 1}
presetEditScreen_WdScrollArea_WdPresetView = {"container": presetEditScreen_PresetEditScreen, "name": "WdScrollArea", "type": "WdPresetView", "visible": 1}
wdScrollArea_lbIcon_QLabel_2 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "lbIcon", "occurrence": 6, "type": "QLabel", "visible": 1}
frRightButtons_lbIcon_WdIcon_11 = {"container": wdToolBar_frRightButtons_QFrame_4, "name": "lbIcon", "type": "WdIcon", "visible": 1}
presetEditScreen_WdPopup_WdPopup = {"container": presetEditScreen_PresetEditScreen, "name": "WdPopup", "type": "WdPopup", "visible": 1}
wdPopup_text_QLabel_9 = {"container": presetEditScreen_WdPopup_WdPopup, "name": "text", "type": "QLabel", "visible": 1}
wdPopup_wdCentral_QFrame_9 = {"container": presetEditScreen_WdPopup_WdPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_div_style_line_height_130_Desea_eliminar_los_preajustes_seleccionados_div_QLabel = {"container": wdPopup_wdCentral_QFrame_9, "text": "<div style=\"line-height:130%\">¿Desea eliminar los preajustes seleccionados?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_16 = {"container": presetEditScreen_WdPopup_WdPopup, "name": "lbText", "type": "QLabel", "visible": 1}
wdPopup_lbText_QLabel_17 = {"container": presetEditScreen_WdPopup_WdPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdScrollArea_lbIcon_QLabel_3 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbIcon", "occurrence": 2, "type": "QLabel", "visible": 1}
frRightButtons_lbIcon_WdIcon_12 = {"container": wdToolBar_frRightButtons_QFrame_2, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdCentral_div_style_line_height_130_Desea_eliminar_los_m_dicos_seleccionados_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">¿Desea eliminar los médicos seleccionados?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_18 = {"container": wdPopup_GenericPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
wdPopup_lbIcon_WdIcon_6 = {"container": wdPopup_GenericPopup, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
wdPopup_wdCentral_QFrame_10 = {"container": wdPopup_LogoffPopup, "name": "wdCentral", "type": "QFrame", "visible": 1}
wdCentral_div_style_line_height_130_Est_seguro_de_que_desea_cerrar_sesi_n_en_el_sistema_div_QLabel = {"container": wdPopup_wdCentral_QFrame_10, "text": "<div style=\"line-height:130%\">¿Está seguro de que desea cerrar sesión en el sistema?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_19 = {"container": wdPopup_LogoffPopup, "name": "lbText", "type": "QLabel", "visible": 1}
frLeftButtons_lbIcon_WdIcon_12 = {"container": wdToolBar_frLeftButtons_QFrame_3, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
wdCentral_div_style_line_height_130_Desea_descartar_los_cambios_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">¿Desea descartar los cambios?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
keyboardPopup_H_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "H", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_d_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "d", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": ".", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_KeyButton_2 = {"aboveWidget": keyboardPopup_p_KeyButton, "container": keyboardPopup_KeyboardPopup, "leftWidget": keyboardPopup_KeyButton, "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_i_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "i", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_g_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": "g", "type": "KeyButton", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_The_name_of_the_preset_already_exists_please_choose_another_name_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">The name of the preset already exists, please choose another name.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
savePresetScreen_lbText_QLabel = {"container": savePresetScreen_SavePresetScreen, "name": "lbText", "type": "QLabel", "visible": 1}
keyboardPopup_btBackspace_WdPushButton = {"container": keyboardPopup_KeyboardPopup, "name": "btBackspace", "type": "WdPushButton", "visible": 1}
keyboardPopup_btNumbersAlphabet_WdPushButton = {"container": keyboardPopup_KeyboardPopup, "name": "btNumbersAlphabet", "type": "WdPushButton", "visible": 1}
keyboardPopup_1_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 1, "type": "KeyButton", "unnamed": 1, "visible": 1}
frRightButtons_lbIcon_WdIcon_13 = {"container": wdToolBar_frRightButtons_QFrame_11, "name": "lbIcon", "type": "WdIcon", "visible": 1}
keyboardPopup_2_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 2, "type": "KeyButton", "unnamed": 1, "visible": 1}
pulseModeWidget_wdPulseEnergyPickerWheel_WdPickerWheel_2 = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "wdPulseEnergyPickerWheel", "type": "WdPickerWheel", "visible": 1}
wdPulseEnergyPickerWheel_btIncrease_WdPushButton_2 = {"container": pulseModeWidget_wdPulseEnergyPickerWheel_WdPickerWheel_2, "name": "btIncrease", "type": "WdPushButton", "visible": 1}
keyboardPopup_3_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 3, "type": "KeyButton", "unnamed": 1, "visible": 1}
pulseModeWidget_wdFrequencyPickerWheel_WdPickerWheel_2 = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "wdFrequencyPickerWheel", "type": "WdPickerWheel", "visible": 1}
wdFrequencyPickerWheel_btIncrease_WdPushButton_2 = {"container": pulseModeWidget_wdFrequencyPickerWheel_WdPickerWheel_2, "name": "btIncrease", "type": "WdPushButton", "visible": 1}
keyboardPopup_4_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 4, "type": "KeyButton", "unnamed": 1, "visible": 1}
wdPopup_lbText_QLabel_20 = {"container": wdPopup_ModeSelectionPopup, "name": "lbText", "occurrence": 6, "type": "QLabel", "visible": 1}
keyboardPopup_6_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 6, "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_7_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 7, "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_8_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 8, "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_9_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 9, "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardPopup_0_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 0, "type": "KeyButton", "unnamed": 1, "visible": 1}
wdPulseEnergyPickerWheel_btDecrease_WdPushButton = {"container": pulseModeWidget_wdPulseEnergyPickerWheel_WdPickerWheel_2, "name": "btDecrease", "type": "WdPushButton", "visible": 1}
savePresetScreen_pbEnterName_WdToolButton = {"container": savePresetScreen_SavePresetScreen, "name": "pbEnterName", "type": "WdToolButton", "visible": 1}
keyboardPopup_keyboard_QWidget = {"container": keyboardPopup_KeyboardPopup, "name": "keyboard", "type": "QWidget", "visible": 1}
wdCentral_MRP_PulseModeButton = {"container": wdPopup_wdCentral_QFrame_3, "text": "MRP", "type": "PulseModeButton", "unnamed": 1, "visible": 1}
wdPulseEnergyPickerWheel_btDecrease_WdPushButton_2 = {"container": pulseModeWidget_wdPulseEnergyPickerWheel_WdPickerWheel, "name": "btDecrease", "type": "WdPushButton", "visible": 1}
keyboardPopup_5_KeyButton = {"container": keyboardPopup_KeyboardPopup, "text": 5, "type": "KeyButton", "unnamed": 1, "visible": 1}
wdCentral_lbIcon_WdIcon_2 = {"container": wdPopup_wdCentral_QFrame_3, "name": "lbIcon", "occurrence": 4, "type": "WdIcon", "visible": 1}
wdPopup_lbIcon_WdIcon_7 = {"container": wdPopup_ModeSelectionPopup, "name": "lbIcon", "occurrence": 6, "type": "WdIcon", "visible": 1}
wdCentral_div_style_line_height_130_N_mero_m_ximo_de_preajustes_Para_crear_nuevos_preajustes_es_necesario_eliminar_otros_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Número máximo de preajustes. Para crear nuevos preajustes, es necesario eliminar otros.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdToolBar_frLeftButtons_QFrame_22 = {"container": savePresetScreen_wdToolBar_WdToolBar, "name": "frLeftButtons", "type": "QFrame", "visible": 1}
frLeftButtons_lbIcon_WdIcon_13 = {"container": wdToolBar_frLeftButtons_QFrame_22, "name": "lbIcon", "type": "WdIcon", "visible": 1}
savePresetScreen_WdPopup_WdPopup = {"container": savePresetScreen_SavePresetScreen, "name": "WdPopup", "type": "WdPopup", "visible": 1}
wdPopup_lbText_QLabel_21 = {"container": savePresetScreen_WdPopup_WdPopup, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
treatmentScreen_lbIcon_WdIcon_3 = {"container": treatmentScreen_TreatmentScreen, "name": "lbIcon", "occurrence": 7, "type": "WdIcon", "visible": 1}
homeScreen_btMyPresets_WdToolButton = {"container": homeScreen_HomeScreen, "name": "btMyPresets", "type": "WdToolButton", "visible": 1}
wdScrollArea_text_QLabel_16 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "text", "type": "QLabel", "visible": 1}
wdScrollArea_wdPresetViewItem_1_WdPresetViewItem = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "wdPresetViewItem_1", "type": "WdPresetViewItem", "visible": 1}
wdScrollArea_text_QLabel_17 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
wdScrollArea_lbIcon_QLabel_4 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "lbIcon", "occurrence": 4, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_18 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
wdScrollArea_btDownArrow_WdPushButton_3 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "btDownArrow", "type": "WdPushButton", "visible": 1}
wdScrollArea_lbText_WdLabel_7 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "lbText", "type": "WdLabel", "visible": 1}
wdScrollArea_lbIcon_QLabel_5 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "lbIcon", "occurrence": 2, "type": "QLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_8 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "lbText", "occurrence": 3, "type": "WdLabel", "visible": 1}
wdScrollArea_gridHolder_QWidget = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "gridHolder", "type": "QWidget", "visible": 1}
wdScrollArea_text_QLabel_19 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_20 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_21 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "text", "occurrence": 2, "type": "QLabel", "visible": 1}
frLeftButtons_lbIcon_WdIcon_14 = {"container": wdToolBar_frLeftButtons_QFrame_5, "name": "lbIcon", "occurrence": 2, "type": "WdIcon", "visible": 1}
wdScrollArea_lbIcon_QLabel_6 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbIcon", "occurrence": 4, "type": "QLabel", "visible": 1}
wdScrollArea_lbIcon_QLabel_7 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbIcon", "occurrence": 6, "type": "QLabel", "visible": 1}
wdScrollArea_lbIcon_QLabel_8 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbIcon", "occurrence": 3, "type": "QLabel", "visible": 1}
wdScrollArea_lbIcon_QLabel_9 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbIcon", "occurrence": 5, "type": "QLabel", "visible": 1}
wdScrollArea_btDownArrow_WdPushButton_4 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "btDownArrow", "type": "WdPushButton", "visible": 1}
wdScrollArea_item_0_WdPhysicianViewItem = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "item_0", "type": "WdPhysicianViewItem", "visible": 1}

systemTestScreen_wdTitleBar_WdTitleBar = {"container": systemTestScreen_SystemTestScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}
wdTitleBar_text_QLabel_22 = {"container": systemTestScreen_wdTitleBar_WdTitleBar, "name": "text", "type": "QLabel", "visible": 1}
systemTestScreen_lbItem_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "lbItem", "type": "QLabel", "visible": 1}
systemTestScreen_lbState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "lbState", "type": "QLabel", "visible": 1}
frLeftButtons_lbText_QLabel_33 = {"container": wdToolBar_frLeftButtons_QFrame_2, "name": "lbText", "occurrence": 2, "type": "QLabel", "visible": 1}
systemTestScreen_pedalWired_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "pedalWired", "type": "QLabel", "visible": 1}
systemTestScreen_pedalWireless_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "pedalWireless", "type": "QLabel", "visible": 1}
systemTestScreen_fiber_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "fiber", "type": "QLabel", "visible": 1}
systemTestScreen_interlock_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "interlock", "type": "QLabel", "visible": 1}
systemTestScreen_window_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "window", "type": "QLabel", "visible": 1}
systemTestScreen_emergency_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "emergency", "type": "QLabel", "visible": 1}
systemTestScreen_rPedal_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "rPedal", "type": "QLabel", "visible": 1}
systemTestScreen_lPedal_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "lPedal", "type": "QLabel", "visible": 1}
systemTestScreen_button_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "button", "type": "QLabel", "visible": 1}
systemTestScreen_buttonState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "buttonState", "type": "QLabel", "visible": 1}
systemTestScreen_lPedalState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "lPedalState", "type": "QLabel", "visible": 1}
systemTestScreen_rPedalState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "rPedalState", "type": "QLabel", "visible": 1}
systemTestScreen_emergencyState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "emergencyState", "type": "QLabel", "visible": 1}
systemTestScreen_windowState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "windowState", "type": "QLabel", "visible": 1}
systemTestScreen_interlockState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "interlockState", "type": "QLabel", "visible": 1}
systemTestScreen_fiberState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "fiberState", "type": "QLabel", "visible": 1}
systemTestScreen_pedalWirelessState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "pedalWirelessState", "type": "QLabel", "visible": 1}
systemTestScreen_pedalWiredState_QLabel = {"container": systemTestScreen_SystemTestScreen, "name": "pedalWiredState", "type": "QLabel", "visible": 1}

keyboardPopup_wdFooter_QWidget = {"container": keyboardPopup_KeyboardPopup, "name": "wdFooter", "type": "QWidget", "visible": 1}
frRightButtons_Add_right_WdToolButton = {"container": wdToolBar_frRightButtons_QFrame_2, "name": "Add_right", "type": "WdToolButton", "visible": 1}
wdCentral_div_style_line_height_130_Maximum_number_of_physicians_for_entire_system_To_create_new_presets_others_need_to_be_deleted_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Maximum number of physicians for entire system. To create new presets others need to be deleted.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdScrollArea_lbText_WdLabel_9 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "occurrence": 6, "type": "WdLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_10 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "occurrence": 4, "type": "WdLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_11 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "occurrence": 2, "type": "WdLabel", "visible": 1}
wdScrollArea_text_QLabel_22 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "text", "occurrence": 5, "type": "QLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_12 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "occurrence": 3, "type": "WdLabel", "visible": 1}
wdScrollArea_lbText_WdLabel_13 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "type": "WdLabel", "visible": 1}
wdScrollArea_btUpArrow_WdPushButton = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "btUpArrow", "type": "WdPushButton", "visible": 1}
wdScrollArea_text_QLabel_23 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "text", "occurrence": 6, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_24 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "text", "occurrence": 3, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_25 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "text", "occurrence": 4, "type": "QLabel", "visible": 1}
wdScrollArea_text_QLabel_26 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "text", "occurrence": 2, "type": "QLabel", "visible": 1}
wdScrollArea_gridHolder_QWidget_2 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "gridHolder", "type": "QWidget", "visible": 1}
wdScrollArea_lbText_WdLabel_14 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "lbText", "occurrence": 5, "type": "WdLabel", "visible": 1}
wdCentral_div_style_line_height_130_Le_nom_saisi_existe_d_j_en_choisir_un_autre_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Le nom saisi existe déjà, en choisir un autre.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Nom_non_sp_cifi_choisir_un_nom_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Nom non spécifié, choisir un nom.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Saisir_le_nom_du_pr_r_glage_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Saisir le nom du préréglage</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
frRightButtons_lbIcon_WdIcon_14 = {"container": wdToolBar_frRightButtons_QFrame_9, "name": "lbIcon", "type": "WdIcon", "visible": 1}
wdCentral_div_style_line_height_130_Les_valeurs_par_d_faut_du_faisceau_de_vis_e_vont_tre_restaur_es_Voulez_vous_continuer_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Les valeurs par défaut du faisceau de visée vont être restaurées. Voulez-vous continuer ?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
changer_le_mot_de_passe_TabItem = {"container": systemSetupScreen_TabBarCustom_2, "text": "Changer le\nmot de\npasse", "type": "TabItem"}
wdCentral_div_style_line_height_130_Souhaitez_vous_supprimer_les_m_decins_s_lectionn_s_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Souhaitez-vous supprimer les médecins sélectionnés ?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Souhaitez_vous_supprimer_les_pr_r_glages_s_lectionn_s_div_QLabel = {"container": wdPopup_wdCentral_QFrame_9, "text": "<div style=\"line-height:130%\">Souhaitez-vous supprimer les préréglages sélectionnés ?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdScrollArea_lbIcon_QLabel_10 = {"container": presetEditScreen_WdScrollArea_WdPresetView, "name": "lbIcon", "type": "QLabel", "visible": 1}
frRightButtons_lbText_QLabel_14 = {"container": wdToolBar_frRightButtons_QFrame_4, "name": "lbText", "type": "QLabel", "visible": 1}
wdCentral_div_style_line_height_130_Ignorer_les_modifications_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Ignorer les modifications ?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
frRightButtons_Restore_to_Defaults_right_WdToolButton = {"container": wdToolBar_frRightButtons_QFrame_10, "name": "Restore to Defaults_right", "type": "WdToolButton", "visible": 1}
importer_Exporter_TabItem = {"container": systemSetupScreen_TabBarCustom_2, "text": "Importer /\nExporter", "type": "TabItem"}
wdCentral_div_style_line_height_130_Voulez_vous_vraiment_vous_d_connecter_du_syst_me_div_QLabel = {"container": wdPopup_wdCentral_QFrame_10, "text": "<div style=\"line-height:130%\">Voulez-vous vraiment vous déconnecter du système ?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Les_valeurs_par_d_faut_des_param_tres_du_syst_me_vont_tre_restaur_es_Voulez_vous_continuer_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Les valeurs par défaut des paramètres du système vont être restaurées. Voulez-vous continuer ?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
puissance_de_cr_te_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Puissance de crête", "type": "HeaderViewItem", "visible": True}
fr_quence_Hz_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Fréquence\n Hz", "type": "HeaderViewItem", "visible": True}
puissance_W_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Puissance\n W", "type": "HeaderViewItem", "visible": True}
mode_d_impulsion_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Mode d'impulsion", "type": "HeaderViewItem", "visible": True}
energie_totale_kJ_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Energie totale\n kJ", "type": "HeaderViewItem", "visible": True}
impulsions_totales_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Impulsions\n totales", "type": "HeaderViewItem", "visible": True}
date_et_Heure_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Date et\nHeure", "type": "HeaderViewItem", "visible": True}
num_ro_de_s_rie_de_la_fibre_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Numéro de série\n de la fibre:", "type": "HeaderViewItem", "visible": True}
taille_de_fibre_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Taille de fibre", "type": "HeaderViewItem", "visible": True}
utilisation_De_Fibre_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Utilisation\nDe Fibre", "type": "HeaderViewItem", "visible": True}
dur_e_laser_totale_mm_ss_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Durée laser totale\n mm:ss", "type": "HeaderViewItem", "visible": True}
wdCentral_div_style_line_height_130_Veuillez_confirmer_que_vous_souhaitez_teindre_le_faisceau_div_QLabel = {"container": wdPopup_wdCentral_QFrame_5, "text": "<div style=\"line-height:130%\">Veuillez confirmer que vous souhaitez éteindre le faisceau.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Connecter_la_cl_USB_et_appuyer_sur_OK_div_QLabel = {"container": wdPopup_wdCentral_QFrame_6, "text": "<div style=\"line-height:130%\">Connecter la clé USB et appuyer sur OK.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
date_et_Heure_HeaderViewItem_2 = {"container": tvLog_QHeaderView_2, "text": "Date et\nHeure", "type": "HeaderViewItem", "visible": True}
code_D_erreur_HeaderViewItem = {"container": tvLog_QHeaderView_2, "text": "Code\nD'erreur", "type": "HeaderViewItem", "visible": True}
description_d_erreur_HeaderViewItem = {"container": tvLog_QHeaderView_2, "text": "Description d’erreur", "type": "HeaderViewItem", "visible": True}
wdCentral_div_style_line_height_130_chec_d_exportation_S_assurer_que_la_cl_USB_est_connect_e_au_syst_me_div_QLabel = {"container": wdPopup_wdCentral_QFrame_6, "text": "<div style=\"line-height:130%\">Échec d’exportation. S’assurer que la clé USB est connectée au système.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
valeurs_par_d_faut_du_faisceau_de_vis_e_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Valeurs par\ndéfaut du\nfaisceau de\nvisée", "type": "TabItem"}
param_tres_du_syst_me_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Paramètres du\nsystème", "type": "TabItem"}
param_tres_de_la_tonalit_d_mission_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Paramètres de\nla tonalité\nd'émission", "type": "TabItem"}
wdCentral_div_style_line_height_130_Det_angitte_navnet_finnes_allerede_vennligst_velg_et_annet_navn_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Det angitte navnet finnes allerede, vennligst velg et annet navn.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Navn_ikke_angitt_vennligst_velg_navn_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Navn ikke angitt, vennligst velg navn.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Vennligst_skriv_inn_navnet_p_forh_ndsinnstillingen_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Vennligst skriv inn navnet på forhåndsinnstillingen.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Standardinnstillingene_for_siktestr_le_vil_bli_gjenopprettet_nsker_du_fortsette_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Standardinnstillingene for siktestråle vil bli gjenopprettet. Ønsker du å fortsette?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
endre_passkode_TabItem = {"container": systemSetupScreen_TabBarCustom_2, "text": "Endre\npasskode", "type": "TabItem"}
wdCentral_div_style_line_height_130_Vil_du_slette_de_valgte_legene_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Vil du slette de valgte legene?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Vil_du_slette_de_valgte_forh_ndsinnstillingene_div_QLabel = {"container": wdPopup_wdCentral_QFrame_9, "text": "<div style=\"line-height:130%\">Vil du slette de valgte forhåndsinnstillingene?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Vil_du_forkaste_endringene_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Vil du forkaste endringene?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
wdCentral_div_style_line_height_130_Standardinnstillingene_for_emisjonstone_vil_bli_gjenopprettet_nsker_du_fortsette_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Standardinnstillingene for emisjonstone vil bli gjenopprettet. Ønsker du å fortsette?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}
innstillinger_for_emisjonstoner_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Innstillinger for\nemisjonstoner", "type": "TabItem"}
importer_eksporter_TabItem = {"container": systemSetupScreen_TabBarCustom_2, "text": "Importer/eksporter", "type": "TabItem"}
standardinnstillinger_for_siktestr_le_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Standardinnstillinger for\nsiktestråle", "type": "TabItem"}
systeminnstillinger_TabItem = {"container": userPreferensesScreen_TabBarCustom, "text": "Systeminnstillinger", "type": "TabItem"}

# Additional object definitions from origin/main

dato_Klokkeslett_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Dato\nKlokkeslett", "type": "HeaderViewItem", "visible": True}

dato_Klokkeslett_HeaderViewItem_2 = {"container": tvLog_QHeaderView_2, "text": "Dato\nKlokkeslett", "type": "HeaderViewItem", "visible": True}

effekt_W_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Effekt\n W", "type": "HeaderViewItem", "visible": True}

feil_Kode_HeaderViewItem = {"container": tvLog_QHeaderView_2, "text": "Feil-\nKode", "type": "HeaderViewItem", "visible": True}

feilbeskrivelse_HeaderViewItem = {"container": tvLog_QHeaderView_2, "text": "Feilbeskrivelse", "type": "HeaderViewItem", "visible": True}

fiber_LOT_nummer_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Fiber LOT-nummer", "type": "HeaderViewItem", "visible": True}

fiberanvendelse_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Fiberanvendelse", "type": "HeaderViewItem", "visible": True}

fiberst_rrelse_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Fiberstørrelse", "type": "HeaderViewItem", "visible": True}

frLeftButtons_wdBottom_QWidget = {"container": wdToolBar_frLeftButtons_QFrame_6, "name": "wdBottom", "type": "QWidget", "visible": 1}

individualPresetScreen_wdTitleBar_WdTitleBar = {"container": individualPresetScreen_IndividualPresetScreen, "name": "wdTitleBar", "type": "WdTitleBar", "visible": 1}

pulseModeWidget_lbUnit_QLabel = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget, "name": "lbUnit", "type": "QLabel", "visible": 1}

pulseModeWidget_lbUnit_QLabel_2 = {"container": treatmentScreen_PulseModeWidget_PulseModeWidget_2, "name": "lbUnit", "type": "QLabel", "visible": 1}

pulser_totalt_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Pulser\n totalt", "type": "HeaderViewItem", "visible": True}

pulsmodus_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Pulsmodus", "type": "HeaderViewItem", "visible": True}

toppeffekt_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Toppeffekt", "type": "HeaderViewItem", "visible": True}

total_energi_kJ_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Total energi\n kJ", "type": "HeaderViewItem", "visible": True}

total_lasertid_mm_ss_HeaderViewItem = {"container": tvLog_QHeaderView, "text": "Total lasertid\n mm:ss", "type": "HeaderViewItem", "visible": True}

total_lasertid_mm_ss_HeaderViewItem_2 = {"container": tvLog_QHeaderView, "occurrence": 2, "text": "Total lasertid\n mm:ss", "type": "HeaderViewItem", "visible": True}

tvLog_0_2_QModelIndex = {"column": 2, "container": wdLogView_tvLog_QTableView_2, "row": 0, "type": "QModelIndex"}

wdCentral_div_style_line_height_130_Bekreft_at_du_vil_deaktivere_siktestr_le_div_QLabel = {"container": wdPopup_wdCentral_QFrame_7, "text": "<div style=\"line-height:130%\">Bekreft at du vil deaktivere siktestråle.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}

wdCentral_div_style_line_height_130_Eksport_mislyktes_Kontroller_at_USB_enheten_er_satt_inn_i_systemet_div_QLabel = {"container": wdPopup_wdCentral_QFrame_8, "text": "<div style=\"line-height:130%\">Eksport mislyktes. Kontroller at USB-enheten er satt inn i systemet.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}

wdCentral_div_style_line_height_130_Er_du_sikker_p_at_du_vil_logge_av_systemet_div_QLabel = {"container": wdPopup_wdCentral_QFrame_2, "text": "<div style=\"line-height:130%\">Er du sikker på at du vil logge av systemet?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}

wdCentral_div_style_line_height_130_Koble_til_USB_pinnen_og_trykk_OK_div_QLabel = {"container": wdPopup_wdCentral_QFrame_8, "text": "<div style=\"line-height:130%\">Koble til USB-pinnen og trykk OK.</div>", "type": "QLabel", "unnamed": 1, "visible": 1}

wdCentral_div_style_line_height_130_Standard_systeminnstillinger_vil_bli_gjenopprettet_nsker_du_fortsette_div_QLabel = {"container": wdPopup_wdCentral_QFrame_5, "text": "<div style=\"line-height:130%\">Standard systeminnstillinger vil bli gjenopprettet. Ønsker du å fortsette?</div>", "type": "QLabel", "unnamed": 1, "visible": 1}

wdPopup_GenericPopup_2 = {"name": "WdPopup", "occurrence": 2, "type": "GenericPopup", "visible": 1, "window": o_ScreenSwitcher}

wdPopup_wdBottom_QWidget_2 = {"container": wdPopup_GenericPopup, "name": "wdBottom", "occurrence": 2, "type": "QWidget", "visible": 1}

wdScrollArea_btUpArrow_WdPushButton_2 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "btUpArrow", "type": "WdPushButton", "visible": 1}

wdScrollArea_item_1_WdPhysicianViewItem_2 = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "item_1", "type": "WdPhysicianViewItem", "visible": 1}

wdScrollArea_item_3_WdPhysicianViewItem = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "item_3", "type": "WdPhysicianViewItem", "visible": 1}

wdScrollArea_item_5_WdPhysicianViewItem = {"container": physicianEditScreen_WdScrollArea_WdPhysicianView, "name": "item_5", "type": "WdPhysicianViewItem", "visible": 1}
