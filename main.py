import pyautogui
import time
import pyperclip
from openai import OpenAI




client = OpenAI(
  api_key="<Your Key Here>",
)

def is_last_message_from_sender(chat_log, sender_name="person_name"):
    messages = chat_log.strip().split("/2025] ")[-1]
    if sender_name in messages:
        return True 
    return False
    
    
pyautogui.click("<whatsapp cordinate>")

while True:
    time.sleep(5)
    pyautogui.moveTo("<start cordinate>")

    pyautogui.hotkey('ctrl', 'c')
    pyautogui.click("<randdom cordinate>")

    chat_history = pyperclip.paste()

    print(chat_history)
    print(is_last_message_from_sender(chat_history))
    if is_last_message_from_sender(chat_history):
        completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a person named <your_name> who speaks hindi as well as english. You are from India and you are a coder. You analyze chat history and output should be the next chat response (text message only)"},
            {"role": "system", "content": "Do not start like this [21:02, 12/6/2024] <other_person_name>: "},
            {"role": "user", "content": chat_history}
        ]
        )

        response = completion.choices[0].message.content
        pyperclip.copy(response)
        pyautogui.click("<reply box cordinate>")

        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1) 

        pyautogui.press('enter')