import pygal
import requests
from datetime import datetime
import re
import os
import time
import webbrowser
from dotenv import load_dotenv



while True:
    print("""Stock Data Visualizer
    ----------

    """)

    #Stock synbol
    while True:
        user_input_ss = input("Enter the stock symbol you are looking for: ")
        clean_user_input_ss = user_input_ss.strip().upper()

        #Check if length is between 1 and 10 and only contains A-Z, 0-9, ".", or "-"
        if (1 <= len(clean_user_input_ss) <= 10
                and re.fullmatch(r'[A-Z0-9.-]+', clean_user_input_ss)):
            break

        print('Invalid input. Stock symbol must be between 1 and 10 characters '
              'and only contain A-Z, 0-9, "." or "-".')
            
    #Chart type
    print("""
    Chart types:
    1. Bar
    2. Line

    """) 

    min_ct = 1
    max_ct = 2
    while True:
        try:
            #Check if input is an integer between 1-2
            user_input_ct = int(input("Enter the chart type you want (1, 2): "))
            
            if min_ct <= user_input_ct <= max_ct:
                break # Exit the loop since the input is valid
            else:
                print(f"Error: The number must be between {min_ct} and {max_ct}.")
             
        except ValueError:  # 3. Handle cases where the user types letters, symbols, or decimals
            print("Error: That is not a valid integer.")
     
    #Time series
    print("""
    Select the time series of the chaet you would like to Generate:
    ‐----------------
    1. Intraday
    2. Daily
    3. Weekly
    4. Monthly
     
    """)
          
    min_ts = 1
    max_ts = 4

    while True:
        # Check if input is an integer between 1 and 4
        try:
            user_input_ts = int(input("Enter the time series option(1, 2, 3, 4): "))
             
            if min_ts <= user_input_ts <= max_ts:
                break # Exit the loop since the input is valid
            else:
                print(f"Error: The number must be between {min_ts} and {max_ts}.")
             
        except ValueError:  # 3. Handle cases where the user types letters, symbols, or decimals
            print("Error: That is not a valid integer.")
     
     
    # Start Date
    while True:
        user_input_sd = input("Enter the start Date (YYYY-MM-DD): ")
        
        #Check format and if date is valid
        try:
            start_date = datetime.strptime(user_input_sd, "%Y-%m-%d")     
            break # Exit the loop because the format is correct and the date exists
         
        except ValueError: # 3. Handle incorrect formats (e.g., MM/DD/YYYY) or invalid dates (e.g., 2026-02-30)
            print("Error: Invalid date or format. Please use the YYYY-MM-DD format.")
     
     
    #End date
    while True:
        user_input_ed = input("Enter the end Date (YYYY-MM-DD): ")
        
        #Check format and if date is valid and not before start date
        try:
            valid_date = datetime.strptime(user_input_ed, "%Y-%m-%d")
            break # Exit the loop because the format is correct and the date exists
         
        except ValueError: print("Error: Invalid date or format. Please use the YYYY-MM-DD format.")
        
        if (user_input_ed <= user_input_sd):
            print("End date must be after Start date.")
            continue




    #Query API and display graph
    #         
        


        while True:
            again = input("Search again? (y/n): ").strip().lower()
            if again in ("y", "n"):
                break
            print("Please enter y or n.")

        if again == "n":
            print("Goodbye!")
            break
        
        #Ask if user wants to continue. y = start from the begining, n= display exit message and close program
