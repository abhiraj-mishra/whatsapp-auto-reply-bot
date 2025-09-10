# Project Overview
This project is a Python-based automated chat responder that utilizes GUI automation and AI to read and respond to messages from a desktop chat application (such as WhatsApp Web). It leverages PyAutoGUI for GUI interactions, Pyperclip for clipboard management, and the OpenAI API for generating intelligent responses. The solution is ideal for building personal chatbots or hands-free customer support agents on GUI-based chat platforms.

## Features
Automatically reads the latest chat message in an active chat window using GUI automation.

Sends context-aware responses powered by OpenAI's GPT models.

Works with any GUI-based chat app (tested on WhatsApp Web).

Customizable for multilingual responses and custom persona/role prompts.

Uses the clipboard for efficient message capture and insertion.

## How It Works
The script monitors the chat window at regular intervals.

It copies the latest chat content using PyAutoGUI to select and Pyperclip to extract text.

It checks if the last message was from a specific sender.

If so, it queries the OpenAI API (with custom instructions) to generate a relevant reply.

The generated response is pasted and sent automatically in the chat application window.

## Requirements
Python 3.7+

pyautogui

pyperclip

openai (for OpenAI API access)

(Optional) Additional libraries for more advanced automation

Install dependencies using pip:

`pip install pyautogui pyperclip openai`

## Usage
Set up your OpenAI API key: Fill in your API key in main.py where indicated.

Adjust GUI coordinates/click points: Update PyAutoGUI actions to match your chat application's layout and window positions.

Run the script:

`python main.py`
The script will now auto-read recent messages and respond contextually using AI.

## Security & Best Practices
Make sure to secure your OpenAI API key and never commit it to public repositories.

Use with accounts/chats where automation is permitted to avoid accidental spam or violation of app terms.

Include exit/kill switches (e.g., a GUI STOP button) when automating UIs for safety.

## Customization Tips
Modify the system/user prompt for different response personalities.

Adapt automation coordinates and sleep intervals to fit other chat applications or UI sizes.

Enhance the logic to support conversation threading, sentiment, or more advanced use cases.

## Credits
Inspired by open-source projects and tutorials for GUI automation and AI chatbots.
