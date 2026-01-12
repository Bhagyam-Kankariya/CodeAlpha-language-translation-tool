Language Translator Web Application

This project is a simple Language Translator Web App built using Flask for the backend and HTML, CSS, and JavaScript for the frontend.
It uses the googletrans Python library to translate text from one language to another in real time.

🚀 Features

Clean and minimal UI

Real-time text translation

Flask REST API integration

Supports source and target language selection

Beginner-friendly full-stack project

🛠️ Technologies Used

Python

Flask

googletrans

HTML

CSS

JavaScript (Fetch API)

📂 Project Structure
language-translator/
│
├── app.py
├── templates/
│   └── index.html
├── README.md

📦 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/Bhagyam-Kankariya/language-translator.git
cd language-translator

2️⃣ Create a Virtual Environment (Optional)
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate

3️⃣ Install Required Libraries
pip install flask googletrans==4.0.0-rc1


⚠️ Important: Use version 4.0.0-rc1 for better compatibility.

▶️ Run the Application
python app.py


Open your browser and visit:

http://127.0.0.1:5000/

💬 How It Works

User enters text to translate.

Selects source and target languages.

JavaScript sends the request to /translate endpoint.

Flask processes the request using googletrans.

Translated text is returned and displayed on the UI.

🌐 Supported Languages

English (en)

Hindi (hi)

You can easily add more languages by adding <option> tags in the HTML file.

🔮 Future Improvements

Add language auto-detection

Improve UI with animations

Add more supported languages

Handle empty input validation

Deploy using Render / Heroku

📄 License

This project is open-source and free for educational use.
