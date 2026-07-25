import streamlit as st
import sqlite3
from google import genai
from  dotenv import load_dotenv
import os

load_dotenv()
API_KEY=os.getenv("GEMINI_API_KEY")
if not API_KEY:
 st.error("GEMINI_API_KEY is not. create a .env file with GEMINI_API_KEY="your_api_key")
 st.stop()



client=genai.Client(api_key=API_KEY)


def get_gemini_response(question,input_prompt):
    Input_prompt=f"{prompt},\nQuetion:{question}"
    
    response=client.models.generate_content(model='genai-2.5-flash',
                                        contents=input_prompt
                                        )
    print(response,text)
    return response.text
        
    import sqlite3    
def read_sql_query(query, db):
            connection = sqlite3.connect(db)
            cursor = connection.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()
            connection.close()
            return rows



# for  row in response:
#         print(row)
#         return (rows)


prompt= """
    you are an expert in converting English question to SQLquery!
    the SQL database has the name Naresh_it_emloyye1 and has the following columns- employee_name,
    employee_role,employee_salary

    for example,
    Example 1- How many enteries of records are present?,
    the SqL command will be something like this SELECT COUNT(*)FROM naresh_it_employee1;

    example2- tell me all the employee working in Data science role?
    the Sql command will be something like this SELECT*FROM Naresh_it_employee
                                                 where employee_role="Data science";
    also the sql code should not have'''and;beginning or endand sql word in output
    """
                                                 



st.set_page_config(page_title="I can Retrieve Any SQL query")
st.header("Gamini App TO Retrieve SQL Data")                   
question=st.text_input("Input:",key="input")
submit=st.button("Ask the question")
if submit:
    response=get_gemini_response(question,prompt)
    print(response)
    responce=read_sql_query(response,"Naresh_it_employee.db")
    st.subheader("the respone is")
    for row in response:
        print(row)
        st.header(row)
                                                
