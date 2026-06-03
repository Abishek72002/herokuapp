import pytest
from pages.input_page import InputsPage


class TestScope:


    def test_entering_page(self,setup_class):
        self.inp=InputsPage(setup_class)
        self.inp.enter_input_page()

    def test_main_text(self,setup_class):
        self.inp = InputsPage(setup_class)
        assert self.inp.get_main_text() == "Inputs"

    def test_sub_text(self,setup_class):
        self.inp = InputsPage(setup_class)
        assert self.inp.get_sub_text() == "Number"

    def test_footer_link(self,setup_class):
        self.inp = InputsPage(setup_class)
        self.inp.click_footer_link()