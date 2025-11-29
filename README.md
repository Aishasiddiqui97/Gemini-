
# AI Chatbot UI - Write-Up

This document provides a summary of the AI Chatbot application built using Python and Streamlit, as per the assignment requirements.

### How the Chatbot Works

The application is a web-based chatbot created with Streamlit, a Python library for building interactive web apps. When a user sends a message, the following happens:
1.  The user's message and the current timestamp are captured and added to the session's chat history.
2.  The message is displayed on the screen with a "user" role.
3.  The chatbot then generates a response by simply echoing the user's message, prefixed with "You said: ".
4.  The chatbot's response is then added to the chat history and displayed on the screen with a "bot" role, creating a conversational turn.
The entire conversation history is stored in Streamlit's `session_state`, ensuring the conversation persists as long as the user's browser tab is open.



### Bonus Features Implemented

To enhance the user experience, the following bonus features from the assignment have been included:
*   **Clear Chat Button:** A button in the sidebar lets the user instantly clear the entire conversation history and start fresh.
*   **Timestamp for Each Message:** Every message, from both the user and the bot, is timestamped (`HH:MM:SS`) to provide context on when the message was sent.
*   **Styled Message Bubbles:** The native `st.chat_message` container is used, which automatically styles user and bot messages differently, resembling modern chat applications.
