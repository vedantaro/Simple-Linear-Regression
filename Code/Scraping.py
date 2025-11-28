# Selenium and necessary imports
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

import pandas as pd
import os

# Function to set up Selenium WebDriver
def Selenium_SetUp():
    """
    Set up the Chrome WebDriver with necessary options for scraping.
    Returns:
        webdriver.Chrome: The Selenium WebDriver instance
    """
    options = Options()
    options.add_argument('--no-sandbox')  # Disables sandboxing for certain environments
    options.add_argument('--disable-dev-shm-usage')  # Disables /dev/shm usage (avoids potential memory issues)
    options.add_argument("--log-level=3")  # Suppresses warning level logs
    # options.add_argument('--headless')  # Uncomment to run browser in headless mode (no GUI)
    options.add_argument('--disable-gpu')  # Disables GPU acceleration
    options.add_argument('--enable-unsafe-swiftshader')  # Optional, for software WebGL rendering
    
    # Initialize and return the WebDriver
    driver = webdriver.Chrome(options=options)
    return driver

# Function to scrape market capitalization data from companiesmarketcap.com
def MarketCap(Driver, Company):
    """
    Scrapes revenue data for a given company from https://companiesmarketcap.com.
    Args:
        Driver (webdriver.Chrome): Selenium WebDriver instance
        Company (str): The name of the company to scrape (in lowercase)
    Returns:
        str: Status message about the result of the scraping process
    """
    try:
        # Prepare the URL for the company's revenue page
        Company = Company.replace(' ', '-')  # Replace spaces with hyphens (URL format)
        URL = f'https://companiesmarketcap.com/{Company}/revenue/'  # Build URL for revenue data
        Driver.get(URL)  # Navigate to the page using the driver

        # Check if the page is a 404 error (page not found)
        Page_404 = Driver.find_elements(By.XPATH, "//div[contains(text(), 'Page not found')]")
        if Page_404: return f"{Company}: 404 - Page Not Found"

        Table = Driver.find_elements(By.CLASS_NAME, 'table') # Find the revenue table on the page
        if not Table: return f"{Company}: Revenue table not found"
        
        Rows = Table[0].find_elements(By.TAG_NAME, 'tr') # Rows
        Header = [Cell.text for Cell in Rows[0].find_elements(By.TAG_NAME, 'th')] + ['Company Name']
        Data = [[Cell.text for Cell in Row.find_elements(By.TAG_NAME, 'td')] + [Company] for Row in Rows[1:]]
        
        File_Path = 'Revenue.xlsx'
        DF = pd.DataFrame(Data, columns=Header) 

        if os.path.exists(File_Path):  # Checks Revenue Excel Exist Or Not
            with pd.ExcelFile(File_Path) as existing_file:
                if 'Revenue' in existing_file.sheet_names: 
                    Exisiting_DF = pd.read_excel(File_Path, sheet_name='Revenue')
                    DF = pd.concat([Exisiting_DF, DF], ignore_index=True)  # Append the new data
                    DF.to_excel(File_Path, sheet_name='Revenue', index=False)  # Create a new sheet
        else:
            DF.to_excel(File_Path, sheet_name='Revenue', index=False)  # Create a new file and sheet

        return f"{Company}: Revenue Data Collected Successfully"
    
    except Exception as E:
        print(E)
        return f'{Company}: Error Occured {type(E).__name__}'

# Main script
if __name__ == '__main__':
    
    Driver = Selenium_SetUp() # Set up the WebDriver

    # List of companies to scrape
    Companies = ["nokia", "blackberry", "kodak", "yahoo", "ibm", "sony", "eastman kodak company"]  
    for Company in Companies: 
        Status = MarketCap(Driver, Company)  
        print(Status) 

    Driver.quit() # Quit the driver after all companies are processed
