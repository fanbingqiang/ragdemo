import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag import RagService

st.title("知识库问答")

if "qa_service" not in st.session_state:
    st.session_state["qa_service"] = RagService()

query = st.text_input("请输入你的问题")

if st.button("发送"):
    if query:
        with st.spinner("思考中..."):
            answer = st.session_state["qa_service"].chain.invoke(query)
            st.write(answer)
    else:
        st.warning("请输入问题")
