import configparser
import os

config = configparser.RawConfigParser()
config.read(os.path.join(os.path.dirname(os.path.dirname(__file__)), "Configurations", "config.ini"))


class ReadConfig:

    @staticmethod
    def get_url():
        url=config.get('base access','c_url')
        return url


    @staticmethod
    def get_username():
        username=config.get('base access','c_username')
        return username


    @staticmethod
    def get_password():
        password = config.get('base access', 'c_password')
        return password


    @staticmethod
    def get_c_invalid_password():
        invalid_password = config.get('base access', 'c_invalid_password')
        return invalid_password


    @staticmethod
    def get_emailID():
        emailID=config.get('base access', 'c_emailID')
        return emailID


    @staticmethod
    def get_upload_file():
        upload_file_path = config.get('base access', 'c_upload_file_path')
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        return os.path.join(project_root, upload_file_path)