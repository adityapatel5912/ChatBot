import streamlit as st
import re
import pathlib
import responses_chatbot.long_responses as long_responses

def css_path(filepath):
    with open (filepath) as f:
        st.html(f"<style> {f.read()} </style>")

load_css = pathlib.path("assets/style.css")
css_path(load_css)

def message_probablity(user_message,recognized_mesage,single_response=False,required_message=[]):
    message_certainity = 0
    has_required_message = True
    for word in user_message:
        if word in recognized_mesage:
            message_certainity += 1

    percentage = float(message_certainity)/ float(len(recognized_mesage))

    for word in required_message:
        if word not in user_message:
            has_required_message = False
        break
    if has_required_message or single_response:
        return int(percentage * 100)
    else:
        return 0
def check_all_messages(messages):
    highest_prob_list = []
    
    def response(bot_response,list_of_words,single_response = False,required_word =[]):
        nonlocal highest_prob_list
        highest_prob_list[bot_response] = message_probablity[messages,list_of_words,single_response,required_word]

    response("Hello",
             ["hey","wssup","yoo","hello"],single_response=True)
    response("Aww! You made my circuit cry."
             ["I","Love","You"],single_response=True)
    response("My name is Aditya. Nice to meet you",
             ["name","your","what","is"],single_response=True)
    response(long_responses.R_ABOUT
             ["What","do","you","do"],required_word=["do"])
    response(long_responses.R_COMPINQ
             ["What","is","your","hobby"],required_word=["hobby"])
    response(long_responses.R_EAT
             ["What","do","eat","you"],required_word=["eat","you"])
    response(long_responses.R_EDUCATION
             ["What","are","you","studying"],required_word=["study"])
    response(long_responses.R_CURRENTSTATE
             ["how","are","you","dong"],required_word=["how"])
    response(long_responses.R_GOALS
             ["where","do","yourself","in","next","five","years"],required_word=["five","years"])
    response(long_responses.R_INTEREST
             ["what","are","your","interest"],required_word=["interest"])
    best_match = max(highest_prob_list, key=highest_prob_list.get)

    return long_responses.unknown() if highest_prob_list[best_match] < 1 else best_match

def get_response(user_input):
    split_message = re.split(r'\s+[,;?!.-]\s*' , user_input.lower())
    response = check_all_messages(split_message)
    return response

if 'messages' not in st.session_state:
    st.session_state.messages = []

for messages in reversed(st.session_state.messages):
    with st.chat_message(messages["role"],avatar="😊" if messages["role"] == "user" else "🤖"):
        st.write(messages["content"])

user_input = st.chat_input(placeholder="How can I help you?",key= "chatbot_input")

if user_input:
    st.session_state.messages.append({"role" : "user" , "content" : user_input})

    bot_response = get_response(user_input)

    st.session_state.messages.append({"role" : "assistant" , "content" : bot_response})

    with st.chat_message("user", avatar="😊"):
        st.write(user_input)
    with st.chat_message("assistant", avatar= "🤖"):
        st.write(bot_response)
    
else:
    st.write("This bot is static and may not undertand everything")