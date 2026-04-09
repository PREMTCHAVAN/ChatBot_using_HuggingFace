# 🤖 Easy ChatBot (Hugging Face + LangChain + Streamlit)

A simple AI chatbot built using **Hugging Face**, **LangChain**, and **Streamlit**.
Anyone can run it locally by adding their own API token.

---

## 🚀 Features

* ChatGPT-like interface (Streamlit)
* Uses Hugging Face LLM (Llama 3)
* Easy setup with `.env` file
* Beginner-friendly project

---

## 🛠️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/PREMTCHAVAN/ChatBot_using_HuggingFace.git
cd ChatBot_using_HuggingFace
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# OR
source venv/bin/activate   # Mac/Linux
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add your Hugging Face API key

Create a `.env` file in the project root:

```text
HUGGINGFACEHUB_API_TOKEN=your_token_here
```

👉 Get your token from: https://huggingface.co/settings/tokens
Make sure to enable **Inference Providers**.

---

### 5️⃣ Run the app

```bash
streamlit run scripts/app.py
```

---

## 💬 Usage

* Open the app in your browser
* Type your question
* Get AI-generated responses instantly

---

## ⚠️ Notes

* Do NOT share your `.env` file (it contains your API key)
* Make sure you accepted access to the model on Hugging Face

---

## 🌟 Future Improvements

* Chat memory
* Streaming responses
* Deployment (Streamlit Cloud)

---

## 👨‍💻 Author

Made by Prem Chavan 🚀
