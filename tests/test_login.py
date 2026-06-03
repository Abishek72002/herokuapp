from pages.login_page import LoginPage
from utilities.readProperties import ReadConfig
import pytest

class TestLogin:

    @pytest.mark.parametrize("username,password,expected_success_message",[
        (ReadConfig.get_username(), ReadConfig.get_password(),"You logged into a secure area!"),
        (ReadConfig.get_username(), ReadConfig.get_c_invalid_password(), "Your password is invalid!"),
        ("", "", "Your username is invalid!")
    ])
    def test_valid_login(self,setup,username,password,expected_success_message):
        self.driver=setup
        self.login=LoginPage(self.driver)
        self.login.enter_login_page()
        self.login.enter_username(username)
        self.login.enter_password(password)
        self.login.click_login()
        actual_success_message=self.login.get_success_message()
        assert expected_success_message==actual_success_message, f"expected: {expected_success_message}, Got: {actual_success_message}"
        if "secure area" in actual_success_message:
            self.login.click_logout()