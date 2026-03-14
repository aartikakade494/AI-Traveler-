AI-Traveler - AI-Powered Travel Planning Assistant

AI-Traveler is an intelligent travel planning application that helps users create travel plans quickly using Artificial Intelligence. Built with Python and Streamlit, it provides an interactive interface where users can generate travel recommendations, explore destinations, and organize travel information efficiently.

✨ Features

🌍 AI Travel Planner - Generate smart travel plans based on destination and preferences
✈️ Flight Information Module - View travel and flight related details
🧠 AI Assistant Agents - AI-powered logic to generate travel suggestions
📋 Structured Travel Information - Organized travel details and recommendations
🎨 Simple Web Interface - Clean and easy interface built using Streamlit
📱 Responsive Layout - Works well on desktop browsers
⚡ Lightweight Application - Fast and simple Python-based architecture

🛠️ Tech Stack

Language: Python
Framework: Streamlit
Architecture: Modular Python Scripts
Environment Management: Python Virtual Environment (venv)
Version Control: Git
Repository Hosting: GitHub

📋 Prerequisites

Python 3.9 or higher installed
Git installed
Internet connection for installing dependencies

🚀 Getting Started

1. Clone the Repository

git clone https://github.com/aartikakade494/AI-Traveler-.git
cd AI-Travel-Planner

2. Create Virtual Environment

python -m venv .venv

3. Activate Virtual Environment

Windows:

.venv\Scripts\activate

4. Install Dependencies

pip install -r requirements.txt

5. Run the Application

streamlit run app.py

Open the URL shown in the terminal (usually http://localhost:8501).

📁 Project Structure

AI-Travel-Planner/

├── agents.py            # AI agents responsible for generating travel logic
├── app.py               # Main Streamlit application entry point
├── config.py            # Configuration settings for the application
├── flights.py           # Flight related travel logic and functions
├── ui.py                # User interface components
├── requirements.txt     # Python dependencies required to run the project
├── .gitignore           # Files and folders ignored by Git
└── README.md            # Project documentation

🧠 Application Flow

User Input: User provides travel destination or preferences
Processing: AI logic processes the input using agents
Travel Planning: Travel suggestions and related information are generated
Display: Results are displayed in the Streamlit interface

📊 Key Functional Modules

AI Agents
Handles intelligent travel planning logic.

Flight Module
Provides travel related flight information.

User Interface
Displays travel results in an interactive Streamlit UI.

🚀 Deployment

This project can be deployed using platforms like:

Streamlit Cloud
Render
Railway
Heroku

Deployment usually involves pushing the code to GitHub and connecting the repository to the deployment platform.

🔒 Security

Sensitive data such as API keys are stored in environment variables.
These files are excluded from GitHub using `.gitignore`.

📄 .gitignore Explanation

The `.gitignore` file prevents unnecessary or sensitive files from being uploaded to GitHub.

Ignored files in this project include:

.venv/
Contains installed Python packages for the virtual environment.

.env
Stores environment variables such as API keys and secret configurations.

**pycache**/ and *.pyc
Temporary Python compiled files generated automatically during execution.

Ignoring these files keeps the repository clean and secure.

📝 Environment Variables

If the application uses APIs, they can be stored in a `.env` file.

Example:

API_KEY=your_api_key_here

These values should never be committed to the repository.

🎯 Purpose of the Project

This project was built to practice and demonstrate:

Python application development
Building AI-based tools
Creating interactive web apps with Streamlit
Managing projects with Git and GitHub
Structuring modular Python applications

🤝 Contributing

Contributions are welcome.
If you would like to improve this project, feel free to fork the repository and submit a pull request.

📄 License

This project is created for educational and learning purposes.

👩‍💻 Author

Aarti Kakade

GitHub: https://github.com/aartikakade494

🙏 Acknowledgments

Python community for development tools
Streamlit for making web apps easy
GitHub for project hosting and version control

Made with ❤️ using Python and Streamlit
