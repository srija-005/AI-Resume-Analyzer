# 💼 AI Interview Preparation Assistant

An interactive Streamlit application powered by **Google Gemini AI** to help candidates prepare for interviews by generating customized questions and providing detailed feedback on their responses.

---

## 🚀 Features

- **Question Generation**: Generate targeted questions for **HR**, **Technical**, or **Behavioural** interviews.
- **AI Answer Evaluation**: Receive a detailed evaluation including:
  - 📊 Score out of 10
  - 💪 Key Strengths
  - ⚠️ Areas for Improvement
  - 💡 Suggestions for crafting an ideal answer
- **Flexible Configuration**: Input your API key via `.env`, Streamlit secrets, or directly in the app's sidebar.

---

## 🛠️ Setup & Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Your API Key
Obtain a free API key from [Google AI Studio](https://aistudio.google.com/).

Set the key in your `.env` file:
```env
GOOGLE_API_KEY=AIzaSy...your_actual_key...
```
*Alternatively, you can enter the API key directly in the application sidebar.*

### 3. Launch the Application
```bash
streamlit run app.py
```
