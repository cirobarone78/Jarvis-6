# import tkinter as tk
# from tkinter import messagebox
# from selenium import webdriver
# from selenium.webdriver.common.keys import Keys
# import time
#
# # Declare WebDriver object globally
# driver = None
#
# # Function to handle the new user flow
# def handle_new_user():
#     global driver  # Access the global driver variable
#     favorite_website = input("Please enter your favorite website: ")
#     # Use Selenium to navigate to the website and guide the user through the login process
#     driver = webdriver.Chrome()  # Assuming you're using Chrome, make sure chromedriver is installed
#     driver.get(favorite_website)
#
#     # Example: Assume the login form has 'username' and 'password' fields
#     username_input = driver.find_element_by_id('txtusercheck')
#     password_input = driver.find_element_by_id('txtpasscheck')
#
#     # Provide login credentials (you may need to change these according to your website)
#     username_input.send_keys("21X007")
#     password_input.send_keys("04sep04")
#
#     # Submit the form (assuming login button has 'submit' id)
#     login_button = driver.find_element_by_id('btnlogin')
#     login_button.click()
#
#     # Sleep for a few seconds to ensure login completes (not recommended, use WebDriverWait instead)
#     time.sleep(5)
#
#     # Train the assistant with any specific data provided during this interaction
#     messagebox.showinfo("Success", "You are now registered as a new user.")
#
# # Function to handle the existing user flow
# def handle_existing_user():
#     global driver  # Access the global driver variable
#     # Retrieve user preferences, including favorite website
#     favorite_website = "https://ecampus.psgtech.ac.in/studzone2/"  # Fetch this from stored data
#     # Use Selenium to navigate to the website and automatically log in
#     driver = webdriver.Chrome()  # Assuming you're using Chrome, make sure chromedriver is installed
#     driver.get(favorite_website)
#
#     # Example: Assume the login form has 'username' and 'password' fields
#     username_input = driver.find_element_by_id('txtusercheck')
#     password_input = driver.find_element_by_id('txtpasscheck')
#
#     # Provide login credentials (you may need to change these according to your website)
#     username_input.send_keys("21X007")
#     password_input.send_keys("04SEP04")
#
#     # Submit the form (assuming login button has 'submit' id)
#     login_button = driver.find_element_by_id('btnlogin')
#     login_button.click()
#
#     # Sleep for a few seconds to ensure login completes (not recommended, use WebDriverWait instead)
#     time.sleep(5)
#
#     messagebox.showinfo("Success", f"Navigating to {favorite_website} and logging in.")
#
# # Create the GUI
# root = tk.Tk()
# root.title("Personalization")
# root.geometry("300x200")
#
# label = tk.Label(root, text="Are you a new or existing user?")
# label.pack()
#
# new_user_button = tk.Button(root, text="New User", command=handle_new_user)
# new_user_button.pack()
#
# existing_user_button = tk.Button(root, text="Existing User", command=handle_existing_user)
# existing_user_button.pack()
#
# root.mainloop()


import subprocess

def run_selenium_side(file_path):
    # Path to the selenium-side-runner executable
    runner_path = "/path/to/selenium-side-runner"

    # Command to run the .side file
    command = [runner_path, file_path]

    # Execute the command
    subprocess.run(command)

if __name__ == "__main__":
    # Specify the path to your .side file
    side_file_path = "/path/to/your/file.side"

    # Call the function to run the .side file
    run_selenium_side(side_file_path)
