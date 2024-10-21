import streamlit as st
from llama_index.core import VectorStoreIndex, Document
from llama_index.llms.openai import OpenAI
import os
import pdfplumber
from docx import Document as DocxDocument
from dotenv import load_dotenv
import json
from PIL import Image
import pytesseract

# Load environment variables from .env file
load_dotenv("")

st.header("Chat with the uploaded docs 💬 📚")

# Sidebar for OpenAI API Key
if 'openai_api_key' not in st.session_state:
    st.session_state.openai_api_key = ""

# Input for OpenAI API Key
st.session_state.openai_api_key = st.sidebar.text_input("Enter your OpenAI API Key:", type="password",
                                                         value=st.session_state.openai_api_key)

# Add a text input for the phone number
if 'phone_number' not in st.session_state:
    st.session_state.phone_number = ""

st.session_state.phone_number = st.sidebar.text_input("Enter your phone number:")

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Ask me a question about the documents you uploaded!"}
    ]

# Function to read PDF files
def read_pdf(file):
    with pdfplumber.open(file) as pdf:
        text = ''
        for page in pdf.pages:
            text += page.extract_text() + '\n'
    return text

# Function to read DOCX files
def read_docx(file):
    doc = DocxDocument(file)
    text = ''
    for paragraph in doc.paragraphs:
        text += paragraph.text + '\n'
    return text

# Specify Tesseract path (adjust if necessary)
pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'

# Function to read image files and extract text
def read_image(file):
    image = Image.open(file)
    text = pytesseract.image_to_string(image)
    return text

@st.cache_resource(show_spinner=False)
def load_data(uploaded_files):
    llm = OpenAI(model="gpt-3.5-turbo", temperature=0.5,
                 system_prompt="You are an expert on the Streamlit Python library and your job is to answer technical questions. Assume that all questions are related to the Streamlit Python library. Keep your answers technical and based on facts – do not hallucinate features.")
    
    docs = []
    with st.spinner("Loading and indexing the documents – hang tight! This should take 1-2 minutes."):
        for uploaded_file in uploaded_files:
            if uploaded_file.type == "application/pdf":
                text = read_pdf(uploaded_file)
                docs.append(Document(text=text))
            elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                text = read_docx(uploaded_file)
                docs.append(Document(text=text))
            elif uploaded_file.type.startswith("image/"):  # Check if it's an image file
                text = read_image(uploaded_file)
                docs.append(Document(text=text))

        index = VectorStoreIndex.from_documents(docs, settings=llm)
        return index

# Function to save the conversation
def save_conversation():
    if st.session_state.phone_number:
        conversation_entry = {
            "phone_number": st.session_state.phone_number,
            "messages": st.session_state.messages
        }
        with open("conversations.json", "a") as f:
            json.dump(conversation_entry, f)
            f.write("\n")
    else:
        st.warning("Please enter a phone number before saving the conversation.")

# Function to load previous conversations
def load_conversations():
    if os.path.exists("conversations.json"):
        with open("conversations.json", "r") as f:
            conversations = []
            for line in f:
                try:
                    conversation = json.loads(line)
                    conversations.append(conversation)
                except json.JSONDecodeError:
                    st.error("Error decoding JSON from conversations file. Please check the file.")
                    continue
            
            # Filter conversations based on the current phone number
            return [conv for conv in conversations if isinstance(conv, dict) and "phone_number" in conv and conv["phone_number"] == st.session_state.phone_number]
    return []

# Function to delete selected conversations
def delete_selected_conversations(selected_indices):
    conversations = load_conversations()
    remaining_conversations = [conv for i, conv in enumerate(conversations) if i not in selected_indices]
    with open("conversations.json", "w") as f:
        for conv in remaining_conversations:
            json.dump(conv, f)
            f.write("\n")

# File uploader for multiple PDF, DOCX, and image files
uploaded_files = st.file_uploader("Upload PDF, DOCX, or image files", type=["pdf", "docx", "jpg", "jpeg", "png"], accept_multiple_files=True)

if uploaded_files and st.session_state.openai_api_key:
    index = load_data(uploaded_files)
    chat_engine = index.as_chat_engine(chat_mode="condense_question", verbose=True)

    # User input for questions
    if prompt := st.chat_input("Your question"):
        st.session_state.messages.append({"role": "user", "content": prompt})

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    if len(st.session_state.messages) > 0 and st.session_state.messages[-1]["role"] != "assistant":
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = chat_engine.chat(prompt)
                st.write(response.response)
                message = {"role": "assistant", "content": response.response}
                st.session_state.messages.append(message)

    if st.button("Save Conversation"):
        if st.session_state.messages:
            st.session_state.confirm_save = True

    if st.session_state.get('confirm_save', False):
        st.warning("Do you want to save the conversation?")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Yes"):
                save_conversation()
                st.success("Conversation saved!")
                st.session_state.confirm_save = False
        with col2:
            if st.button("No"):
                st.session_state.confirm_save = False

    if st.button("End Conversation"):
        st.session_state.messages = []
        st.success("Conversation ended. You can start a new one!")

else:
    st.sidebar.warning("Please enter your OpenAI API key and upload PDF, DOCX, or image files to proceed.")

# Sidebar to toggle visibility of previous conversations
if 'show_conversations' not in st.session_state:
    st.session_state.show_conversations = False

if st.sidebar.button("Toggle Previous Conversations"):
    st.session_state.show_conversations = not st.session_state.show_conversations

# Show previous conversations if the toggle is enabled
if st.session_state.show_conversations:
    st.sidebar.subheader("Your Previous Conversations")
    conversations = load_conversations()

    if conversations:
        selected_indices = []
        for i, conv in enumerate(conversations):
            st.sidebar.write(f"Conversation {i + 1}:")
            for message in conv["messages"]:
                st.sidebar.write(f"{message['role']}: {message['content']}")
            # Checkbox for selecting conversation to delete
            if st.sidebar.checkbox(f"Select Conversation {i + 1} for Deletion", key=f"delete_checkbox_{i}"):
                selected_indices.append(i)

        if st.sidebar.button("Delete Selected Conversations"):
            if selected_indices:
                delete_selected_conversations(selected_indices)
                st.success("Selected conversations deleted. Please Refresh to See the Effect!")
                st.session_state.messages = []  # Optional: reset messages for a fresh start

    else:
        st.sidebar.write("No previous conversations found.")
else:
    st.sidebar.write("Previous conversations are hidden. Click 'Toggle Previous Conversations' to show.")
