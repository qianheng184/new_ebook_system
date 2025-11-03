import csv
import pandas as pd
from io import StringIO


def parse_csv_file(file):
    """解析CSV文件"""
    try:
        # 使用pandas读取CSV文件
        df = pd.read_csv(file)
        return df
    except Exception as e:
        raise ValueError(f'CSV文件格式错误: {str(e)}')


def validate_book_row(row):
    """验证图书数据行"""
    errors = []
    
    # 检查必需字段
    if not row.get('书名'):
        errors.append('缺少必需字段: 书名')
    
    if not row.get('作者'):
        errors.append('缺少必需字段: 作者')
    
    if not row.get('ISBN'):
        errors.append('缺少必需字段: ISBN')
    
    # 验证出版年份
    if row.get('出版年份'):
        try:
            year = int(row['出版年份'])
            if year < 1000 or year > 9999:
                errors.append('出版年份格式错误')
        except ValueError:
            errors.append('出版年份必须是数字')
    
    # 验证库存数量
    if row.get('库存数量'):
        try:
            stock = int(row['库存数量'])
            if stock < 0:
                errors.append('库存数量不能为负数')
        except ValueError:
            errors.append('库存数量必须是数字')
    
    return errors
