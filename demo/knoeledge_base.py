import hashlib

import config_data as config
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from file_history_store import FileHistoryStore


def get_string_md5(input_str: str, encoding='utf-8'):
    """计算字符串的md5"""
    str_bytes = input_str.encode(encoding)
    md5_obj = hashlib.md5()
    md5_obj.update(str_bytes)
    return md5_obj.hexdigest()


class KnoeledgeBaseService(object):
    """知识库上传服务"""

    def __init__(self):
        self.history_store = FileHistoryStore()
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separator=config.separator,
            length_function=len,
        )
        self.chroma = Chroma(
            collection_name=config.collection_name,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v3"),
            persist_directory=config.chroma_db_path,
        )

    def upload_by_string(self, data, filename):
        md5_hex = get_string_md5(data)
        if self.history_store.exists_by_md5(md5_hex):
            return "[跳过]"
        if len(data) > config.max_split_char_number:
            knowledge_chunks = self.splitter.split_text(data)
        else:
            knowledge_chunks = [data]

        self.chroma.add_texts(
            knowledge_chunks,
            metadatas=[{"source": filename}] * len(knowledge_chunks),
        )
        self.history_store.add_record(
            filename=filename, md5=md5_hex, chunk_count=len(knowledge_chunks)
        )
        return "success"


if __name__ == '__main__':
    pass
