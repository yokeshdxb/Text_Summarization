
# 🧠 Text Summarization API (FastAPI + Gemini)

> A simple, production-ready API that summarizes input text using **Google Gemini Pro** via FastAPI.  
> Includes endpoints for ✍️ text 📄 summarization.

---

## 🚀 Features

- 📝 Summarize long texts into short, meaningful summaries  
- 🔤 Generate creative content (stories, intros, descriptions)  
- 🌐 Translate text between languages  
- ⚡ Built with **FastAPI**, integrates **Gemini Pro**  
- 🔐 Secure with API Key  
- ✅ UI support at `/docs`

---

## 🏗️ Architecture

```
[ Client (UI ) ]
            │
            ▼
     [ FastAPI App ]
            │
     /summarize, /generate-story, /translate
            │
            ▼
    [ Google Gemini Pro API ]
            │
            ▼
      [ Summarized Output ]
```

---

## 📁 Project Structure

```
.
├── app.py                   # Main FastAPI app with endpoints
├── requirements.txt         # Dependencies
├── README.md                # Project documentation
├── .env                     # Secure config storage
└── static/
    └── diagram.png          # Architecture image (optional)
```

---

## 📦 Installation

```bash
git clone https://github.com/yourusername/text-summarization-api.git
cd text-summarization-api
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_google_gemini_api_key
GEMINI_API_URL=https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent
```

---

## ⚙️ API Endpoints

---

### 1. `/summarize`  
**Method:** POST  
**Input:**
```json
{
  "text": "The Indian Space Research Organisation (ISRO)...",
  "max_tokens": 100
}
```

**Output:**
```json
{
  "summary": "ISRO launched Chandrayaan-3 to explore the Moon’s south pole."
}
```


## 🧪 Testing via Swagger

Run the app locally:

```bash
uvicorn app:app --reload
```

Then open: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🔐 Security Tips

- Store `GEMINI_API_KEY` securely in `.env`  
- Use rate limiting or API gateway for public deployment  
- Add HTTPS and Auth headers for production

---

## 🧠 Prompt Engineering Tips

| Task         | Prompt Style Example                             |
|--------------|--------------------------------------------------|
| Summarization| "Summarize the following in simple words:"       |

---

## 📌 TODO / Enhancements

- [ ] Add Streamlit or React Frontend  
- [ ] Add logging and error tracking  
- [ ] Add unit tests  
- [ ] Dockerize the app  

---

## 👨‍💻 Author

**Yokesh**  


