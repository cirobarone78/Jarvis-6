import pyautogui as pg
import time
from fuzzywuzzy import fuzz
import subprocess
import psutil

def os_open(app):
    pg.press('win')
    time.sleep(1)
    pg.write(app)
    pg.write(" ")
    time.sleep(1)
    pg.press('enter')
    time.sleep(1)

    #maximize
    pg.hotkey('win','up')



    # time.sleep(3)

    # screen_width, screen_height = pg.size()

    # # Define the coordinates of the top-right corner
    # top_right_x = screen_width - 1  # 0-indexed, so we subtract 1
    # top_right_y = 0


    # time.sleep(2)
    # # Perform a click at the top-right corner
    # pg.click(top_right_x-1, top_right_y-1,duration=2)

def close_application(app):
    # pname = None  # Initialize pname outside the loop
    for proc in psutil.process_iter(['pid', 'name']):
        # Check if the process name contains "app"
        if app in proc.info['name'].lower():
            # Terminate the process
            proc.terminate()
            print("App terminated successfully.")
            return
    print("App not found.")

    running_processes = psutil.process_iter()
    # for process in running_processes:
    #     ratio = fuzz.ratio(process.name().replace(".exe", ""), app)
        # processName = process.name().lower()
        # if ratio >= 30 or app.lower() in process.name().lower():
        #     if app in processName:
        #         pname = process.name()  # Update pname when a matching process is found
        #         print("Strings are approximately the same.")
        #         break  # Exit loop once a matching process is found
        # else:
        #     print("Strings are different.")
    # if pname:
    #     print("PNAME: "+pname)
    #     try:
    #         # Run taskkill command to close the application
    #         result = subprocess.run(['taskkill', '/F', '/IM', pname], capture_output=True, text=True)
    #         # Check if the command was successful
    #         if result.returncode == 0:
    #             print(f"Successfully closed {app}.")
    #         else:
    #             print(f"Failed to close {app}.")
    #             print("Error:", result.stderr)
    #     except Exception as e:
    #         print("An error occurred:", e)
    # else:
    #     print(f"No matching process found for {app}.")

