# 🚀 AI Content Studio

AI Content Studio is a Generative AI-powered application that helps users create high-quality content for multiple purposes using Large Language Models (LLMs). It provides an intuitive interface to generate, rewrite, summarize, and translate text with customizable tones and styles.

## 📌 Features

- ✍️ AI Content Generation
- 📝 Text Summarization
- 🌐 Language Translation
- 🔄 Content Rewriting
- 🎭 Tone Customization
- ⚡ Fast API Backend
- 🖥️ Interactive Streamlit Interface
- 🤖 Powered by Groq LLM

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- Python
- FastAPI

### AI & LLM
- Groq API
- Llama 3 Model

### Libraries
- LangChain
- python-dotenv
- requests
- Pydantic

---

## 📂 Project Structure

```text
AI_Content_Studio/
│
├── backend/
│   ├── generator.py
│   ├── main.py
│   └── utils.py
│
├── app.py
├── requirements.txt
├── .env
├── README.md
└── assets/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/RATNA2005/AI_Content_Studio.git
```

```bash
cd AI_Content_Studio
```

---

### 2. Create Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / Mac**

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create a `.env` File

```env
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Backend

```bash
uvicorn backend.main:app --reload
```

Backend will start on

```
http://127.0.0.1:8000
```

---

## ▶️ Run the Streamlit App

```bash
streamlit run app.py
```

---

## 💡 How It Works

1. Enter your content topic.
2. Choose the platform or task.
3. Select the desired writing tone.
4. AI generates high-quality content.
5. Copy or download the generated output.

---

## 📷 Application Preview

Add screenshots here.

Example:

```
screenshots/
├── home.png
├── output.png
└── rewrite.png
```

---

## 📌 Supported Tasks

- Blog Writing
- Social Media Posts
- Article Generation
- Content Rewriting
- Text Summarization
- Translation
- Email Drafting
- Professional Content
- Creative Writing

---

## 🚀 Future Improvements

- PDF Export
- Word Document Export
- Multi-language Support
- AI Image Generation
- Voice-to-Text
- Text-to-Speech
- User Authentication
- Content History
- Prompt Templates
- Dark Mode

---

## 📈 Learning Outcomes

This project helped in understanding:

- Generative AI
- Prompt Engineering
- FastAPI Development
- Streamlit Applications
- API Integration
- Environment Variables
- LLM-based Content Generation
- Python Backend Development

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Added new feature"
```

4. Push to GitHub.

```bash
git push origin feature-name
```

5. Create a Pull Request.

---

## 👩‍💻 Author

**Ratna Khanna**

- 🎓 B.Tech CSE (AI & ML), UPES Dehradun
- 💻 Python | Java | Generative AI | Agentic AI
- 🔗 GitHub: https://github.com/RATNA2005


## 📄 License

This project is licensed under the MIT License.
