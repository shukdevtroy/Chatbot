---
title: Chatbot
emoji: 🚀
colorFrom: purple
colorTo: yellow
sdk: streamlit
sdk_version: 1.39.0
app_file: app.py
pinned: false
license: mit
short_description: This is a chatbot for RAG.
thumbnail: >-
  https://cdn-uploads.huggingface.co/production/uploads/65d594d99621f3f1b14d776d/qkXqIgpkcC7J0gXoJp0zU.png
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference

Sure! Here's a sample `README.md` file for your Hugging Face Space project that includes information about the app, installation instructions, usage, and features:

```markdown
# Chat with the Streamlit Docs 💬 📚

This Streamlit application allows users to chat with documents uploaded in PDF or DOCX format using OpenAI's GPT model. The application extracts text from the uploaded documents and enables users to ask questions based on that content.

## Features

- **Upload PDF and DOCX Files**: Users can upload multiple documents to extract text from.
- **Chat Interface**: A simple chat interface to interact with the assistant.
- **Conversation History**: Save, load, and delete previous conversations.
- **OpenAI Integration**: Utilize OpenAI's language model for accurate and context-aware responses.

## Requirements

- Python 3.7 or higher
- Streamlit
- llama_index
- pdfplumber
- python-docx
- python-dotenv

## Installation

1. Clone the repository or download the files.
2. Install the required packages:

   ```bash
   pip install streamlit llama_index pdfplumber python-docx python-dotenv
   ```

3. Create a `.env` file in the root directory and add your OpenAI API key:

   ```plaintext
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Usage

1. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```

2. Open your web browser and go to `http://localhost:8501`.
3. Enter your OpenAI API key in the sidebar.
4. Upload your PDF or DOCX files.
5. Ask questions about the content of the uploaded documents!

## Conversation Management

- **Save Conversation**: You can save the current conversation to a JSON file.
- **Load Previous Conversations**: Review and delete past conversations from the sidebar.

## Note

Make sure to follow the usage guidelines for the OpenAI API, including rate limits and responsible usage policies.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments

- [Streamlit](https://streamlit.io/)
- [OpenAI](https://openai.com/)
- [pdfplumber](https://github.com/jsvine/pdfplumber)
- [python-docx](https://python-docx.readthedocs.io/en/latest/)

---

Feel free to reach out if you have any questions or feedback!
```

You can adjust any sections as needed to better match your project's specifics!