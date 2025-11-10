import streamlit as st
from sql_generator import generate_sql
from config import SNOWFLAKE_CONFIG
import snowflake.connector
import pandas as pd
import datetime


st.title("Snowflake Analyst - Monitoring Automation Bot")
question = st.text_input("Ask your monitoring question (e.g., How many files failed yesterday?)")


table_metadata = """
Table: file_status
Columns:
- file_name (string)
- status (string) ['FAILED', 'PROCESSED', 'LOADED', 'PARTIALLY_LOADED']
- load_date (date)
"""

def run_query(sql):
    ctx = snowflake.connector.connect(**SNOWFLAKE_CONFIG)
    cur = ctx.cursor()
    cur.execute(sql)
    df = cur.fetch_pandas_all()
    cur.close()
    ctx.close()
    return df

if st.button("Run Query"):
    if question:
        try:
            with st.spinner("Generating SQL and fetching results..."):
                # Generate SQL from user question
                sql = generate_sql(question, table_metadata)
                st.code(sql, language='sql')

                # Run SQL and get result
                df = run_query(sql)

                # Handle empty results
                if df.empty:
                    st.warning("✅ Query ran successfully, but no changes or data found.")
                else:
                    st.success("✅ Query executed successfully!")
                    st.dataframe(df)

                    # Export to Excel
                    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
                    filename = f"Monitoring_Report_{timestamp}.xlsx"
                    df.to_excel(filename, index=False)
                    with open(filename, "rb") as f:
                        st.download_button("Download Excel Report", f, file_name=filename)
        except Exception as e:
            st.error(f"❌ Something went wrong: {e}")














# import streamlit as st
# from sql_generator import generate_sql
# from config import SNOWFLAKE_CONFIG
# import snowflake.connector
# import pandas as pd
# import datetime

# # UI
# st.title("C360 Analyst - Monitoring Automation Bot")
# question = st.text_input("Ask your monitoring question (e.g., How many files failed yesterday?)")

# # Table metadata (example)
# table_metadata = """Table: file_status
# Columns:
# - file_name (string)
# - status (string) ['FAILED', 'PROCESSED', 'LOADED', 'PARTIALLY_LOADED']
# - load_date (date)
# """

# def run_query(sql):
#     ctx = snowflake.connector.connect(**SNOWFLAKE_CONFIG)
#     cur = ctx.cursor()
#     cur.execute(sql)
#     df = cur.fetch_pandas_all()
#     cur.close()
#     ctx.close()
#     return df

# if st.button("Run Query"):
#     if question:
#         try:
#             with st.spinner("Generating SQL and fetching results..."):
#                 sql = generate_sql(question, table_metadata)
#                 st.code(sql, language='sql')

#                 df = run_query(sql)
#                 st.success("Query executed successfully!")
#                 st.dataframe(df)

#                 # Export option
#                 if not df.empty:
#                     timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
#                     filename = f"Monitoring_Report_{timestamp}.xlsx"
#                     df.to_excel(filename, index=False)
#                     with open(filename, "rb") as f:
#                         st.download_button("Download Excel Report", f, file_name=filename)
#         except Exception as e:
#             st.error(f"Something went wrong: {e}")
