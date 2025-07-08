# import datetime
# import time
# import speech_recognition as sr
# import pyttsx3
#
# class Reminder:
#     def __init__(self):
#         self.reminders = {}
#
#     def set_reminder(self, reminder_text, remind_at):
#         self.reminders[reminder_text] = remind_at
#
#     def check_reminders(self):
#         current_time = datetime.datetime.now()
#         for reminder_text, remind_at in list(self.reminders.items()):
#             if current_time >= remind_at:
#                 print(f"Reminder: {reminder_text}")
#                 del self.reminders[reminder_text]
#
#     def display_reminders(self):
#         if self.reminders:
#             print("Current Reminders:")
#             for reminder_text, remind_at in self.reminders.items():
#                 print(f"{reminder_text} at {remind_at}")
#         else:
#             print("No reminders set.")
#
# def get_audio():
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         audio = r.listen(source)
#     try:
#         text = r.recognize_google(audio)
#         print("You said:", text)
#         return text
#     except sr.UnknownValueError:
#         print("Sorry, could not understand audio.")
#         return ""
#     except sr.RequestError as e:
#         print("Could not request results; {0}".format(e))
#         return ""
#
# def speak(text):
#     engine = pyttsx3.init()
#     engine.say(text)
#     engine.runAndWait()
#
# def main():
#     reminder = Reminder()
#
#     while True:
#         speak("Do you want to set a reminder or an alarm?")
#         choice = get_audio().lower()
#
#         if "reminder" in choice:
#             speak("What do you want to be reminded about?")
#             reminder_text = get_audio()
#             speak("When do you want to be reminded?")
#             speak("Please specify date and time in YYYY-MM-DD HH:MM:SS format.")
#             remind_at_str = get_audio()
#             try:
#                 remind_at = datetime.datetime.strptime(remind_at_str, '%Y-%m-%d %H:%M:%S')
#                 reminder.set_reminder(reminder_text, remind_at)
#                 speak("Reminder set successfully.")
#             except ValueError:
#                 speak("Invalid date/time format. Please try again.")
#
#         elif "alarm" in choice:
#             speak("What time do you want to set the alarm for?")
#             speak("Please specify time in HH:MM:SS format.")
#             alarm_time_str = get_audio()
#             try:
#                 alarm_time = datetime.datetime.strptime(alarm_time_str, '%H:%M:%S')
#                 while True:
#                     current_time = datetime.datetime.now().strftime('%H:%M:%S')
#                     if current_time == alarm_time_str:
#                         speak("Alarm!")
#                         break
#                     time.sleep(1)
#             except ValueError:
#                 speak("Invalid time format. Please try again.")
#
#         elif "display" in choice:
#             reminder.display_reminders()
#
#         elif "quit" in choice:
#             speak("Exiting...")
#             break
#
#         else:
#             speak("Sorry, I didn't understand that. Please try again.")
#
#         reminder.check_reminders()
#         time.sleep(1)
#
# if __name__ == "__main__":
#     main()
import time

import speech_recognition as sr
import pyttsx3
import datetime
import re
import time

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
            return query.lower()
        except sr.UnknownValueError:
            speak("Sorry, I could not understand what you said.")
            return ""
        except sr.RequestError as e:
            speak("Sorry, I am facing some technical issues.")
            return ""

def set_alarm():
    speak("What time would you like to set the alarm for?")
    alarm_time = listen()
    if alarm_time:
        # Using regular expression to extract time from user's input
        match = re.search(r'\b\d{1,2}:\d{2} [ap]m\b', alarm_time)
        if match:
            alarm_time = match.group()
            try:
                alarm_time = datetime.datetime.strptime(alarm_time, "%I:%M %p")
                current_time = datetime.datetime.now()
                alarm_time = alarm_time.replace(year=current_time.year, month=current_time.month, day=current_time.day)
                if alarm_time < current_time:
                    alarm_time += datetime.timedelta(days=1)
                delta_time = alarm_time - current_time
                seconds = delta_time.total_seconds()
                speak(f"Alarm set for {alarm_time.strftime('%I:%M %p')}.")
                return seconds
            except ValueError:
                speak("Sorry, I could not understand the time.")
        else:
            speak("Sorry, I could not understand the time format.")

if __name__ == "__main__":
    speak("Hello! I am your alarm assistant.")
    while True:
        speak("What would you like me to do?")
        command = listen()
        if "set alarm" in command:
            time_diff = set_alarm()
            if time_diff:
                time.sleep(time_diff)
                speak("Wake up! It's time.")
                break
        elif "exit" in command:
            speak("Goodbye!")
            break

