#  Text-to-SQL AI Assistant

This is a Streamlit web application that allows users to ask questions in plain English, automatically generates SQL queries using Google Gemini AI models, and fetches results from a SQLite database (`university.db`). Results can also be translated to Nepali.

---

## Features

- Convert English questions to SQL queries using **Google Gemini 2.5-flash**
- Execute SQL queries on a local **SQLite database**
- Translate query results to **Nepali**
- Simple  Streamlit UI
- Error handling and query validation

---
## Project Structure
TEXTTOSQL/
│
├── app.py              # Main application entry point
├── sql.py              # SQL generation logic
├── check.py            # Query validation / testing logic
├── university.db       # SQLite database
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
├── .env                # Environment variables
├── env/                # Virtual environment
└── .gitignore          # Ignored files


## Database Schema

### STUDENT
| NAME | CLASS | SECTION | MARKS | Id |

### EMPLOYEE
| NAME | Caste | Id |

### Persons
| image | PersonID | FirstName | LastName |

### Orders
| OrderID | OrderNumber | PersonID |

---

## Setup Instructions

1. **Clone this repository**
```bash
git clone https://github.com/Ayusha-Karkii/Text-To-SQL-AI.git
cd TextToSql

2. **Create a virtual environment**
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # macOS/Linux

3. **Install dependencies**
pip install -r requirements.txt

4. **Add your Google API key**
Create a .env file in the project root:
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY

5. **Run the app**
streamlit run app.py

