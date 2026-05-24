from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.chat_models import ChatTongyi
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from demo.vector_stores import VectorStoreService
import demo.config_data as config


class RagService(object):
    """RAG 问答服务"""

    def __init__(self):
        self.vector_store = VectorStoreService(
            embedding=DashScopeEmbeddings(model=config.embedding_model_name)
        )
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", "你是一个知识库助手，请根据上下文回答问题。"),
            ("user", "上下文：{context}\n\n问题：{input}"),
        ])
        self.chat_model = ChatTongyi(model=config.chat_model_name)
        self.chain = self._get_chain()

    def _get_chain(self):
        retriever = self.vector_store.get_retriever()

        def format_docs(docs: list[Document]):
            if not docs:
                return "无相关文档"
            return "\n\n".join(f"文档片段：{doc.page_content}" for doc in docs)

        chain = (
            {
                "input": RunnablePassthrough(),
                "context": retriever | format_docs,
            }
            | self.prompt_template
            | self.chat_model
            | StrOutputParser()
        )
        return chain


if __name__ == '__main__':
    res = RagService().chain.invoke("你好")
    print(res)
