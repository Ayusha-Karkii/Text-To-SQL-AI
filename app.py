import os
import sqlite3
from dotenv import load_dotenv
import streamlit as st
from google import genai

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

# =====================
# Helper Functions
# =====================

def get_gemini_response(question, prompt):
    """Generate SQL query using Gemini 2.5-flash."""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt[0] + "\n\n" + question
    )
    return response.candidates[0].content.parts[0].text

def translate_to_nepali(text):
    """Translate given text to Nepali using Gemini."""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Translate the following text to Nepali without transliteration:\n{text}"
    )
    return response.candidates[0].content.parts[0].text

def read_sql_query(sql, db="university.db"):
    """Execute SQL query and return results."""
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.commit()
    conn.close()
    return rows

# =====================
# Prompt for Gemini
# =====================
prompt = ["""
You are an expert in converting English questions to SQL queries.
The application interacts with these tables:

1. STUDENT(NAME, CLASS, SECTION, MARKS, Id)
2. EMPLOYEE(NAME, Caste, Id)
3. Persons(PersonID, FirstName, LastName)
4. Orders(OrderID, OrderNumber, PersonID)

Do not include code formatting. Return valid SQL queries only.
"""]

# =====================
# Streamlit App
# =====================
st.set_page_config(
    page_title="Text-to-SQL AI Assistant",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Text-to-SQL AI Assistant")
st.markdown("""
Ask any question in plain English and the AI will generate a SQL query
and fetch results from the `university.db` database. You can also translate
results to Nepali.
""")

# --- Session state ---
if "query_result" not in st.session_state:
    st.session_state["query_result"] = None
if "translate" not in st.session_state:
    st.session_state["translate"] = False

# --- Input ---
question = st.text_input("Enter your question:", placeholder="e.g., How many students are in the Java class?")

col1, col2, _ = st.columns([1,1,2])

with col1:
    submit = st.button("Generate SQL & Execute")

with col2:
    translate = st.button("Translate Results to Nepali")

if translate:
    st.session_state["translate"] = not st.session_state["translate"]

# --- Generate SQL & fetch data ---
if submit and question.strip():
    try:
        sql_query = get_gemini_response(question, prompt)
        st.subheader("Generated SQL Query:")
        st.code(sql_query)

        # Basic validation: SQL should start with SELECT
        if sql_query.strip().lower().startswith("select"):
            data = read_sql_query(sql_query)
            st.session_state["query_result"] = data
        else:
            st.error("Generated query is not a SELECT statement. Check your question or prompt.")
    except Exception as e:
        st.error(f"Error generating SQL query: {e}")

# --- Display results ---
if st.session_state["query_result"]:
    st.subheader("Query Results:")
    for row in st.session_state["query_result"]:
        if st.session_state["translate"]:
            try:
                nepali_text = translate_to_nepali(str(row))
                st.text(nepali_text)
            except Exception as e:
                st.text(f"Error translating row: {row}")
        else:
            st.text(row)
