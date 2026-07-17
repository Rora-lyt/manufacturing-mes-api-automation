import pytest
import pyodbc
from debug_talk import DubugTalk
import pymysql  # 导入 pymysql 库（MySQL 数据库）
from common.yaml_util import clear_extract_file

@pytest.fixture(scope='session',autouse=True)
def clear_extract():
    clear_extract_file()
