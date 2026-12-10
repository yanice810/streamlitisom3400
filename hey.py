import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "Product": ["A", "B", "C"],
    "Sales": [100, 200, 150]
})

# 俾用戶網頁上面直接改表格
edited_df = st.data_editor(df)

st.markdown("### Updated Sales Chart")
st.bar_chart(edited_df.set_index("Product"))
