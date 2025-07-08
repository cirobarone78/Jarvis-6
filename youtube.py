import speech_recognition as sr
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

def recognize_input():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)
        recognizer.pause_threshold = 1.5

        print("Listening... Say something:")
        try:
            audio = recognizer.listen(source, timeout=10)
            text = recognizer.recognize_google(audio)
            print(f"User (Voice): {text}")
            return text.lower()
        except sr.UnknownValueError:
            print("Sorry, I couldn't understand the audio.")
            return None
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            return None

def open_google():
    print("Opening Google...")
    driver = webdriver.Chrome()  # You need to have the ChromeDriver executable in your PATH or specify its path here
    driver.get("https://www.google.com/")
    return driver

def open_youtube(driver):
    print("Opening YouTube...")
    driver.get("https://www.youtube.com/")

def search_youtube(driver, query):
    search_box = driver.find_element("name", "search_query")
    search_box.clear()  # Clear the search box
    search_box.send_keys(query)
    search_box.send_keys(Keys.RETURN)

# Main program
web_driver = None
while True:
    user_input = recognize_input()

    if user_input:
        if "stop" in user_input:
            print("Exiting program...")
            break
        elif "open chrome" in user_input:
            web_driver = open_google()
        elif "open youtube" in user_input:
            web_driver = open_google()
            if web_driver:
                open_youtube(web_driver)
            else:
                print("Please open a web page first, for example, say 'open Chrome'.")
        elif "search for" in user_input and web_driver:
            query_start_index = user_input.find("search for") + len("search for")
            search_query = user_input[query_start_index:].strip()
            print(f"Searching YouTube for: {search_query}")
            search_youtube(web_driver, search_query)
        else:
            print("Invalid command. Please say 'open Google', 'open YouTube', or 'search for [query]'.")


# import speech_recognition as sr
# from selenium import webdriver
# from selenium.webdriver.common.keys import Keys
# import time
# import os
#
# def recognize_input():
#     recognizer = sr.Recognizer()
#
#     with sr.Microphone() as source:
#         recognizer.adjust_for_ambient_noise(source, duration=2)
#         recognizer.pause_threshold = 1.5
#
#         print("Listening... Say something:")
#         try:
#             audio = recognizer.listen(source, timeout=10)
#             text = recognizer.recognize_google(audio)
#             print(f"User (Voice): {text}")
#             return text.lower()
#         except sr.UnknownValueError:
#             print("Sorry, I couldn't understand the audio.")
#             return None
#         except sr.RequestError as e:
#             print(f"Could not request results from Google Speech Recognition service; {e}")
#             return None
#
# def open_incognito_window():
#     print("Opening Incognito Window...")
#     chrome_options = webdriver.ChromeOptions()
#     chrome_options.add_argument("--incognito")
#     driver = webdriver.Chrome(options=chrome_options)
#     driver.maximize_window()
#     return driver
#
# def open_google():
#     print("Opening Google...")
#     driver = webdriver.Chrome()  # You need to have the ChromeDriver executable in your PATH or specify its path here
#     driver.get("https://www.google.com/")
#     return driver
#
# def minimize_window(driver):
#     print("Minimizing Window...")
#     driver.minimize_window()
#
# def open_history(driver):
#     print("Opening History...")
#     driver.get("chrome://history/")
#
# def open_downloads(driver):
#     print("Opening Downloads...")
#     driver.get("chrome://downloads/")
#
# def previous_tab(driver):
#     print("Moving to Previous Tab...")
#     driver.find_element_by_tag_name('body').send_keys(Keys.CONTROL + Keys.SHIFT + Keys.TAB)
#
# def next_tab(driver):
#     print("Moving to Next Tab...")
#     driver.find_element_by_tag_name('body').send_keys(Keys.CONTROL + Keys.TAB)
#
# def close_tab(driver):
#     print("Closing Tab...")
#     driver.find_element_by_tag_name('body').send_keys(Keys.CONTROL + 'w')
#
# def close_window(driver):
#     print("Closing Window...")
#     driver.close()
#
# def clear_browsing_history(driver):
#     print("Clearing Browsing History...")
#     driver.get('chrome://settings/clearBrowserData')
#     time.sleep(1)
#     driver.find_element_by_xpath('//settings-ui').send_keys(Keys.ENTER)
#
# def open_paint():
#     print("Opening Paint...")
#     os.system("start mspaint")
#
# def draw_line():
#     print("Drawing a Line...")
#
# def undo():
#     print("Undoing...")
#
# def pick_red_color():
#     print("Picking Red Color...")
#
# def draw_square():
#     print("Drawing a Square...")
#
# def draw_rectangular_spiral():
#     print("Drawing a Rectangular Spiral...")
#
# def open_notepad():
#     print("Opening Notepad...")
#     os.system("start notepad")
#
# def type_in_notepad(text):
#     print(f"Typing '{text}' in Notepad...")
#
# def refresh_this_pc():
#     print("Refreshing This PC...")
#
# def play_music():
#     print("Playing Music...")
#
# def volume_down():
#     print("Volume Down...")
#
# def mute():
#     print("Muting...")
#
# def volume_up():
#     print("Volume Up...")
#
# def close_music():
#     print("Closing Music...")
#
# def play_movie():
#     print("Playing Iron Man movie from your computer...")
#
# # Main program
# web_driver = None
# while True:
#     user_input = recognize_input()
#
#     if user_input:
#         if "stop" in user_input:
#             print("Exiting program...")
#             break
#         elif "open chrome" in user_input:
#             web_driver = open_google()
#         elif "open incognito" in user_input:
#             web_driver = open_incognito_window()
#         elif "minimise window" in user_input:
#             if web_driver:
#                 minimize_window(web_driver)
#             else:
#                 print("Please open a window first.")
#         elif "open history" in user_input:
#             if web_driver:
#                 open_history(web_driver)
#             else:
#                 print("Please open a window first.")
#         elif "open downloads" in user_input:
#             if web_driver:
#                 open_downloads(web_driver)
#             else:
#                 print("Please open a window first.")
#         elif "previous tab" in user_input:
#             if web_driver:
#                 previous_tab(web_driver)
#             else:
#                 print("Please open a window first.")
#         elif "next tab" in user_input:
#             if web_driver:
#                 next_tab(web_driver)
#             else:
#                 print("Please open a window first.")
#         elif "close tab" in user_input:
#             if web_driver:
#                 close_tab(web_driver)
#             else:
#                 print("Please open a window first.")
#         elif "close window" in user_input:
#             if web_driver:
#                 close_window(web_driver)
#                 web_driver = None
#             else:
#                 print("Please open a window first.")
#         elif "clear browsing history" in user_input:
#             if web_driver:
#                 clear_browsing_history(web_driver)
#             else:
#                 print("Please open a window first.")
#         elif "open paint" in user_input:
#             open_paint()
#         elif "draw a line" in user_input:
#             draw_line()
#         elif "undo" in user_input:
#             undo()
#         elif "pick red color" in user_input:
#             pick_red_color()
#         elif "draw a square" in user_input:
#             draw_square()
#         elif "draw a rectangular spiral" in user_input:
#             draw_rectangular_spiral()
#         elif "open notepad" in user_input:
#             open_notepad()
#         elif "type" in user_input and "notepad" in user_input:
#             text_start_index = user_input.find("type") + len("type")
#             text = user_input[text_start_index:].strip()
#             type_in_notepad(text)
#         elif "refresh this pc" in user_input:
#             refresh_this_pc()
#         elif "play music" in user_input:
#             play_music()
#         elif "vol down" in user_input:
#             volume_down()
#         elif "mute" in user_input:
#             mute()
#         elif "vol up" in user_input:
#             volume_up()
#         elif "close music" in user_input:
#             close_music()
#         elif "play ironman movie" in user_input:
#             play_movie()
#         else:
#             print("Invalid command.")
