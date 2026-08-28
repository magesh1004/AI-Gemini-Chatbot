# 💬 Gemini AI Chatbot

An interactive AI chatbot built with **Python, Streamlit, and Google Gemini API**. 
The application provides a simple conversational interface where users can interact 
with Gemini models, maintain conversation context, switch between supported models, 
and securely provide their API key through environment variables or the application UI.

---

## 🚀 Features

- 🤖 AI-powered conversations using Google Gemini
- 💬 Interactive chat interface built with Streamlit
- 🧠 Maintains conversation history during the active session
- 🔄 Supports switching between available Gemini models
- 🔐 Secure API key input using password-type fields
- 🌱 Supports loading the Gemini API key from a `.env` file
- 🗑️ Clear conversation functionality
- ⚡ Cached Gemini client initialization for improved performance
- ❌ Error handling for API and client initialization failures
- 📱 Clean and responsive Streamlit interface
- 🔧 Easy to configure and run locally

---

## 🛠️ Technologies Used

- **Python**
- **Streamlit**
- **Google Gemini API**
- **Google GenAI Python SDK**
- **python-dotenv**

---

## 🏗️ Application Architecture

```text
User
  │
  ▼
Streamlit Chat Interface
  │
  ├── Model Selection
  ├── API Key Configuration
  ├── Conversation History
  └── User Message
          │
          ▼
    Google Gemini API
          │
          ▼
     AI Generated Response
          │
          ▼
    Streamlit Chat Interface

    