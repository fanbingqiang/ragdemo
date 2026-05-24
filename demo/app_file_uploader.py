import streamlit as st
import time

from knoeledge_base import KnoeledgeBaseService

st.title("知识库上传")

if "upload_service" not in st.session_state:
    st.session_state["upload_service"] = KnoeledgeBaseService()

uploaded_file = st.file_uploader(
    "上传txt文件",
    type=['txt'],
    accept_multiple_files=False,
)

if uploaded_file is not None:
    file_name = uploaded_file.name
    file_size = uploaded_file.size / 1024

    st.subheader(f"文件名：{file_name}")
    st.write(f"大小：{file_size:.2f} KB")

    text = uploaded_file.getvalue().decode("utf-8")

    with st.spinner("处理中..."):
        time.sleep(1)
        result = st.session_state["upload_service"].upload_by_string(text, file_name)
        st.write(result)
