import json
import os
from datetime import datetime


class FileHistoryStore(object):
    """文件上传历史记录存储"""

    def __init__(self, history_path: str = "./file_history.json"):
        self.history_path = history_path
        self._records = self._load()

    def _load(self) -> list[dict]:
        if not os.path.exists(self.history_path):
            return []
        try:
            with open(self.history_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []

    def _save(self):
        with open(self.history_path, "w", encoding="utf-8") as f:
            json.dump(self._records, f, ensure_ascii=False, indent=2)

    def add_record(self, filename: str, md5: str, file_size: float = 0, chunk_count: int = 0):
        """添加一条上传记录"""
        record = {
            "filename": filename,
            "md5": md5,
            "file_size": file_size,
            "chunk_count": chunk_count,
            "upload_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        self._records.append(record)
        self._save()

    def exists_by_md5(self, md5: str) -> bool:
        """通过md5检查是否已上传"""
        return any(r["md5"] == md5 for r in self._records)

    def exists_by_filename(self, filename: str) -> bool:
        """通过文件名检查是否已上传"""
        return any(r["filename"] == filename for r in self._records)

    def get_record_by_md5(self, md5: str) -> dict | None:
        """通过md5获取记录"""
        for r in self._records:
            if r["md5"] == md5:
                return r
        return None

    def get_all_records(self) -> list[dict]:
        """获取所有历史记录"""
        return list(self._records)

    def clear(self):
        """清空历史记录"""
        self._records = []
        self._save()
