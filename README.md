## Project Overview
This is 'The internet-heroku app' application which is developed for  
web automation practice. I made some script for some pages and tests
        
## Tech Stack
I used Selenium-python to do automation in POM structured Pytest framework.
This project contains several folders for dedicated purpose.

## Project Structure
pages - page files for each page we are going to test. contains the script to access the elements present in that page Each method will contain each element to access.

test - Contains a test file which will cover multiple scenarios basically getting connection from page file to locate elements. each method will contain 1 scenario.

configurations - contains config.ini file which actually holds url, username, password etc. This will pass data from config.ini -> readProperties.py
-> conftest.py -> test files. To give a input to the tests, we use this config.ini file.

utilities -  readproperties.py , this files actually passing url, username, password from cnofig.ini to   here. In test file we are getting date from here.

screenshots - In case of failure, screenshots will be saved here.

conftest.py - this is a python file present directly in the main directory. which will help to avoid the duplication code, we basically write the block of code which is frequently used in pages and test like setup and teardown, mode of browser, type of browser to open, etc.

pytest.ini - ini file present directly in the main directory. which is used to write the description of markers we are usig in tests, so it will not show warning in console..


## How to Setup & Run
pip install -r requirements.txt
pytest tests/

## Pages Covered
checkbox, dynamic elements page, drag and drop, alert page, input page, drop down page, dynamic controls, iframe page, entry Ad page, login page.

## Tech Stack
