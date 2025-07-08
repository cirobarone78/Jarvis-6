# import openai
# import speech2text as s2t
#
# openai.api_key = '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'
#
# def chat():
#     print("\nSay 'stop listening' to stop")
#     while True:
#         text = s2t.english_speech_to_text()
#
#         if not text:
#             continue
#
#         if text.lower() == 'stop listening':
#             break
#
#         response = openai.ChatCompletion.create(
#             model="gpt-3.5-turbo",
#             messages=[
#                 {"role": "system", "content": "Your name is Jarvis and you're a virtual assistant."},
#                 {"role": "user", "content": text},
#             ]
#         )
#
#         print(response['choices'][0]['message']['content'])


import openai
import speech2text as s2t

openai.api_key = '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'

def chat():
    print("\nSay 'stop listening' to stop")
    while True:
        text = input("You: ")

        if not text:
            continue

        if text.lower() == 'stop listening':
            break

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Your name is Jarvis and you're a virtual assistant."},
                {"role": "user", "content": text},
            ]
        )

        print(response['choices'][0]['message']['content'])

