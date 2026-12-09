import pytest
import os
from selenium.webdriver.common.keys import Keys
from pages.add_remove_page import AddRemoveButton
from pages.checkbox_page import CheckboxPage
from pages.dropdown_page import DropDownPage
from pages.alert_page import AlertPage
from pages.dynamic_page import Dynamicpage
from pages.drag_and_drop_page import Dragnddrop
from pages.horizontal_slider_page import HorizontalSlider
from pages.hover_page import Hover
from pages.iframe_page import IframePage
from pages.dynamic_controls_page import DynamicControls
from pages.entryAd_page import AdPage
from pages.infinite_scroll_page import InfiniteScroll
from pages.key_press_page import KeyPress
from pages.login_page import LoginPage
from utilities.readProperties import ReadConfig
from pages.forget_password_page import ForgetPasswordPage
from pages.file_upload_page import FileUploadPage
from pages.sorted_table_page import SortTable
from pages.multiple_windows_page import MultipleWindows
from pages.dynamic_loading_page import DynamicLoading
from pages.context_menu_page import ContextMenu
from pages.basic_auth_page import BasicAuthPage


class TestUiElements:

    @pytest.mark.parametrize("username,password,expected_success_message", [
        (ReadConfig.get_username(), ReadConfig.get_password(), "You logged into a secure area!"),
        (ReadConfig.get_username(), ReadConfig.get_c_invalid_password(), "Your password is invalid!"),
        ("", "", "Your username is invalid!")
    ])
    def test_valid_login(self, setup, username, password, expected_success_message):
        self.driver = setup
        self.login = LoginPage(self.driver)
        self.login.enter_login_page()
        self.login.enter_username(username)
        self.login.enter_password(password)
        self.login.click_login()
        actual_success_message = self.login.get_success_message()
        assert expected_success_message == actual_success_message, f"expected: {expected_success_message}, Got: {actual_success_message}"
        if "secure area" in actual_success_message:
            self.login.click_logout()

    @pytest.mark.dropdown
    def test_select_option(self, setup):
        selection = "Option 1"
        self.driver = setup
        self.dd = DropDownPage(self.driver)
        self.dd.open_dropdown_page()
        self.dd.select_by_visible_text(selection)

    @pytest.mark.dropdown
    def test_verify_selected_option(self, setup):
        selection = "Option 1"
        self.driver = setup
        self.dd = DropDownPage(self.driver)
        self.dd.open_dropdown_page()
        self.dd.select_by_visible_text(selection)
        actual_selection = self.dd.currently_selected_option()
        expected_selection = "Option 1"
        assert expected_selection == actual_selection, f"expected: {expected_selection}, Got: {actual_selection}"

    @pytest.mark.checkbox
    def test_checkbox1(self, setup):
        self.driver = setup
        self.cb = CheckboxPage(self.driver)
        self.cb.open_checkbox_page()
        self.cb.click_checkbox1()

    @pytest.mark.checkbox
    def test_checkbox2(self, setup):
        self.driver = setup
        self.cb = CheckboxPage(self.driver)
        self.cb.open_checkbox_page()
        self.cb.click_checkbox2()

    @pytest.mark.checkbox
    def test_checkbox_return(self, setup):
        self.driver = setup
        self.cb = CheckboxPage(self.driver)
        self.cb.open_checkbox_page()
        self.cb.click_checkbox1()
        self.cb.click_checkbox2()
        checkbox_status = self.cb.checkbox_selected_or_not()
        assert checkbox_status["checkbox_1"]
        assert checkbox_status["checkbox_2"] is False

    @pytest.mark.alert
    def test_js_alert(self, setup):
        self.driver = setup
        self.alt = AlertPage(self.driver)
        self.alt.open_alert_page()
        self.alt.click_js_alert()
        self.alt.accept_alert()
        result = self.alt.get_result_text()
        assert result == "You successfully clicked an alert"

    @pytest.mark.alert
    def test_js_confirm(self, setup):
        self.driver = setup
        self.alt = AlertPage(self.driver)
        self.alt.open_alert_page()
        self.alt.click_js_confirm()
        self.alt.dismiss_alert()
        result = self.alt.get_result_text()
        assert result == "You clicked: Cancel"

    @pytest.mark.alert
    def test_js_prompt(self, setup):
        self.driver = setup
        keys = "abishek"
        self.alt = AlertPage(self.driver)
        self.alt.open_alert_page()
        self.alt.click_js_prompt()
        self.alt.send_keys_to_alert(keys)
        result = self.alt.get_result_text()
        assert result == f"You entered: {keys}"

    @pytest.mark.loading
    def test_dynamic_loading_explicit(self, setup):
        self.driver = setup
        self.load = Dynamicpage(self.driver)
        self.load.open_dynamic_page()
        self.load.click_example1()
        self.load.click_start()
        self.load.wait_for_loading_to_finish()
        assert self.load.get_finish_text() == "Hello World!"

    @pytest.mark.loading
    def test_dynamic_loading_fluent(self, setup):
        self.driver = setup
        self.load = Dynamicpage(self.driver)
        self.load.open_dynamic_page()
        self.load.click_example1()
        self.load.click_start()
        assert self.load.get_finish_text() == "Hello World!"

    @pytest.mark.drag
    def test_perform_drag_and_drop_a_to_b(self, setup):
        self.driver = setup
        self.drag = Dragnddrop(self.driver)
        self.drag.enter_drag_and_drop_page()
        self.drag.locate_a_and_b()
        self.drag.perform_drag_and_drop_a_to_b()
        text_a, text_b = self.drag.grb_text_from_columns()
        assert text_a == 'B'
        assert text_b == 'A'

    @pytest.mark.drag
    def test_perform_drag_and_drop_b_to_a(self, setup):
        self.driver = setup
        self.drag = Dragnddrop(self.driver)
        self.drag.enter_drag_and_drop_page()
        self.drag.locate_a_and_b()
        self.drag.perform_drag_and_drop_b_to_a()
        text_a, text_b = self.drag.grb_text_from_columns()
        assert text_a == 'B'
        assert text_b == 'A'

    @pytest.mark.iframe
    def test_open_iframe_page(self, setup):
        self.driver = setup
        self.ifm = IframePage(self.driver)
        self.ifm.open_iframe_main_page()
        self.ifm.open_iframe_page()
        self.ifm.switch_to_iframe()
        actual_text = self.ifm.get_iframe_text()
        assert actual_text == "Your content goes here."

    @pytest.mark.iframe
    def test_open_nested_bottom_frame_page(self, setup):
        self.driver = setup
        self.ifm = IframePage(self.driver)
        self.ifm.open_iframe_main_page()
        self.ifm.open_nested_frame_page()
        self.ifm.switch_to_bottom_frame()
        actual_text = self.ifm.get_bottom_frame_text()
        assert actual_text == "BOTTOM"

    @pytest.mark.iframe
    def test_open_nested_left_frame_page(self, setup):
        self.driver = setup
        self.ifm = IframePage(self.driver)
        self.ifm.open_iframe_main_page()
        self.ifm.open_nested_frame_page()
        self.ifm.switch_to_top_frame()
        self.ifm.switch_to_left_frame()
        actual_text = self.ifm.get_left_frame_text()
        assert actual_text == "LEFT"

    @pytest.mark.iframe
    def test_open_nested_middle_frame_page(self, setup):
        self.driver = setup
        self.ifm = IframePage(self.driver)
        self.ifm.open_iframe_main_page()
        self.ifm.open_nested_frame_page()
        self.ifm.switch_to_top_frame()
        self.ifm.switch_to_middle_frame()
        actual_text = self.ifm.get_middle_frame_text()
        assert actual_text == "MIDDLE"

    @pytest.mark.iframe
    def test_open_nested_right_frame_page(self, setup):
        self.driver = setup
        self.ifm = IframePage(self.driver)
        self.ifm.open_iframe_main_page()
        self.ifm.open_nested_frame_page()
        self.ifm.switch_to_top_frame()
        self.ifm.switch_to_right_frame()
        actual_text = self.ifm.get_right_frame_text()
        assert actual_text == "RIGHT"

    @pytest.mark.parametrize("action, expected_message", [
        ("remove", "It's gone!"),
        ("add", "It's back!")
    ])
    @pytest.mark.dynamic_controls
    def test_add_and_remove_button(self, setup, action, expected_message):
        self.driver = setup
        self.dyc = DynamicControls(self.driver)
        self.dyc.open_dynamic_control_page()

        if action == "remove":
            self.dyc.remove_and_add_checkbox_button()

        elif action == "add":
            self.dyc.remove_and_add_checkbox_button()
            self.dyc.remove_and_add_checkbox_button()

        actual_text = self.dyc.get_checkbox_text()
        assert actual_text == expected_message

    @pytest.mark.parametrize("action, expected_message", [
        ("Enable", "It's enabled!"),
        ("Disable", "It's disabled!")
    ])
    @pytest.mark.dynamic_controls
    def test_enable_disable_input_button(self, setup, action, expected_message):
        self.driver = setup
        self.dyc = DynamicControls(self.driver)
        self.dyc.open_dynamic_control_page()

        if action == "Enable":
            self.dyc.enable_and_disable_input_button()

        elif action == "Disable":
            self.dyc.enable_and_disable_input_button()
            self.dyc.enable_and_disable_input_button()

        actual_text = self.dyc.get_input_text()
        assert actual_text == expected_message

    @pytest.mark.entryad
    def test_entry_ad_page(self, setup):
        self.driver = setup
        self.ad = AdPage(self.driver)
        self.ad.open_entry_ad_page()
        self.ad.close_ad_page()

    @pytest.mark.forget
    def test_forget_password(self, setup):
        self.driver = setup
        self.fp = ForgetPasswordPage(self.driver)
        self.fp.enter_forget_password_page()
        self.fp.enter_emailID(ReadConfig.get_emailID())
        self.fp.click_submit()
        actual_text = self.fp.getting_text()
        assert actual_text == "Your e-mail's been sent!"
    @pytest.mark.upload
    def test_successful_upload_file(self, setup):
        self.driver = setup
        self.upload_file = ReadConfig.get_upload_file()
        self.up = FileUploadPage(self.driver)
        self.up.open_file_upload_page()
        self.up.uploading_file(self.upload_file)
        self.up.hitting_submit()
        actual_text = self.up.get_acknowledge_text()
        filename = os.path.basename(self.upload_file)
        assert actual_text == filename

    @pytest.mark.upload
    def test_unsuccessful_upload_file(self, setup):
        self.driver = setup
        self.up = FileUploadPage(self.driver)
        self.up.open_file_upload_page()
        self.up.hitting_submit()
        actual_text = self.up.get_unsuccessful_text()
        assert actual_text == "Internal Server Error"

    @pytest.mark.sortTable
    def test_sort_table(self, setup):
        self.driver = setup
        self.st = SortTable(self.driver)
        self.st.get_sort_table_page()
        expected_data = self.st.sorting_the_list_by_ourself()
        self.st.click_sort_button()
        actual_data = self.st.adding_data_to_variable()
        assert expected_data == actual_data, f"expected: {expected_data}, Got: {actual_data}"

    @pytest.mark.multipleWindows
    def test_multiple_windows_handle_parent(self, setup):
        self.driver = setup
        self.mw = MultipleWindows(self.driver)
        self.mw.enter_multiple_windows_page()
        parent = self.driver.current_window_handle
        self.mw.opening_new_window()
        self.mw.switching_to_child_window(parent)
        self.mw.switching_to_parent_window(parent)
        actual_parent_text = self.mw.getting_parent_window_text()
        expected_parent_text = "Opening a new window"
        assert actual_parent_text == expected_parent_text, f"expected:{expected_parent_text},Got:{actual_parent_text}"

    @pytest.mark.multipleWindows
    def test_multiple_windows_handle_child(self, setup):
        self.driver = setup
        self.mw = MultipleWindows(self.driver)
        self.mw.enter_multiple_windows_page()
        parent = self.driver.current_window_handle
        self.mw.opening_new_window()
        self.mw.switching_to_child_window(parent)
        actual_child_text = self.mw.getting_child_window_text()
        expected_child_text = "New Window"
        assert actual_child_text == expected_child_text, f"expected:{expected_child_text},Got:{actual_child_text}"

    @pytest.mark.parametrize("locator", [
        DynamicLoading.DYNAMIC_LOAD_ONE, DynamicLoading.DYNAMIC_LOAD_TWO])
    @pytest.mark.dynamicLoading
    def test_dynamic_loading_one(self, setup, locator):
        self.driver = setup
        self.dl = DynamicLoading(self.driver)
        self.dl.opening_dynamic_loading_page()
        self.dl.opening_dynamic_load(locator)
        self.dl.hitting_start_button()
        actual_text = self.dl.getting_finish_text()
        expected_text = "Hello World!"
        assert actual_text == expected_text, f"expected:{expected_text}, Actual{actual_text}"

    @pytest.mark.contextMenu
    def test_context_menu(self, setup):
        self.driver = setup
        self.cm = ContextMenu(self.driver)
        self.cm.opening_context_menu_page()
        self.cm.clicking_context_box()
        actual_alert_text = self.cm.switching_to_alert_and_accepting()
        expected_alert_text = "You selected a context menu"
        assert expected_alert_text == actual_alert_text, f"expected:{expected_alert_text}, Actual{actual_alert_text}"

    @pytest.mark.keyPress
    @pytest.mark.parametrize("key_to_press, expected_text", [
        (Keys.ESCAPE, "ESCAPE"),
        (Keys.SHIFT, "SHIFT"),
        (Keys.TAB, "TAB"),
        (Keys.BACKSPACE, "BACK_SPACE"),
    ])
    def test_key_press(self, setup, key_to_press, expected_text):
        self.driver = setup
        self.kp = KeyPress(self.driver)
        self.kp.opening_key_press_page()
        self.kp.giving_input(key_to_press)
        result_text = self.kp.getting_acknowledgement_text()
        assert result_text == expected_text

    @pytest.mark.infinetescroll
    def test_infinite_scroll(self, setup):
        self.driver = setup
        self.ifs = InfiniteScroll(self.driver)
        self.ifs.open_infinite_scroll_page()
        old_elements = self.ifs.get_elements_count()
        while old_elements <= 14:
            self.ifs.scroll_to_bottom()
            current_elements = self.ifs.get_elements_count()
            old_elements = current_elements
        assert old_elements >= 14

    @pytest.mark.basicAuth
    def test_basic_auth_page(self, setup):
        self.driver = setup
        self.ba = BasicAuthPage(self.driver)
        self.ba.open_basic_auth_page()
        expected_message = "Congratulations! You must have the proper credentials."
        actual_message = self.ba.get_acknowledge_message()
        assert expected_message == actual_message, f"Expected:{expected_message}, Actual:{actual_message}"

    @pytest.mark.hover
    @pytest.mark.parametrize("index,expected_name",
                             [(0, "user1"),
                              (1, "user2"),
                              (2, "user3")
                              ])
    def testing_hover_page(self, setup, index, expected_name):
        self.driver = setup
        self.h = Hover(self.driver)
        self.h.open_hover_page()
        self.h.hover_over_user(index)
        actual_name = self.h.get_caption_text(index)
        assert expected_name == actual_name, f"Expected_name:{expected_name}, Actual_name:{actual_name}"

    def testing_add_and_delete_button(self, setup):
        self.driver = setup
        self.adr = AddRemoveButton(self.driver)
        self.adr.open_add_and_remove_page()
        self.adr.adding_delete_button()
        self.adr.removing_delete_button()
        remaining_delete_buttons = self.adr.get_delete_button_count()
        assert remaining_delete_buttons == 0

    @pytest.mark.slider
    @pytest.mark.parametrize("input_value,expected_value", [
        (10, "3"),
        (25, "3.5"),
        (35, "4")
    ])
    def testing_horizontal_slider(self, setup, input_value, expected_value):
        self.driver = setup
        self.hs = HorizontalSlider(self.driver)
        self.hs.enter_horizontal_slider_page()
        self.hs.move_slider(input_value)
        actual_value = self.hs.get_range_value()
        assert actual_value == expected_value