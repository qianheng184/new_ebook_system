from django.core.management.base import BaseCommand
import pandas as pd
from apps.books.models import Book
from apps.categories.models import Category


class Command(BaseCommand):
    help = '从CSV文件导入图书数据'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='CSV文件路径')

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        
        try:
            # 读取CSV文件
            df = pd.read_csv(csv_file)
            
            success_count = 0
            failed_count = 0
            
            self.stdout.write(self.style.SUCCESS(f'开始导入 {len(df)} 条记录...'))
            
            for index, row in df.iterrows():
                try:
                    # 检查必需字段
                    if not row.get('书名') or not row.get('作者') or not row.get('ISBN'):
                        self.stdout.write(self.style.WARNING(
                            f'行 {index + 2}: 缺少必需字段'
                        ))
                        failed_count += 1
                        continue
                    
                    # 检查ISBN是否重复
                    if Book.objects.filter(isbn=row['ISBN']).exists():
                        self.stdout.write(self.style.WARNING(
                            f'行 {index + 2}: ISBN {row["ISBN"]} 已存在'
                        ))
                        failed_count += 1
                        continue
                    
                    # 处理分类
                    category = None
                    if row.get('分类'):
                        category, created = Category.objects.get_or_create(
                            name=row['分类']
                        )
                    
                    # 创建图书
                    book = Book.objects.create(
                        title=row['书名'],
                        author=row['作者'],
                        isbn=row['ISBN'],
                        publisher=row.get('出版社', ''),
                        publish_year=int(row.get('出版年份', 0)) if row.get('出版年份') else 0,
                        category=category,
                        description=row.get('简介', ''),
                        stock_total=int(row.get('库存数量', 1)),
                        stock_available=int(row.get('库存数量', 1)),
                    )
                    
                    success_count += 1
                    
                except Exception as e:
                    self.stdout.write(self.style.ERROR(
                        f'行 {index + 2}: {str(e)}'
                    ))
                    failed_count += 1
            
            self.stdout.write(self.style.SUCCESS(
                f'\n导入完成！成功: {success_count}, 失败: {failed_count}'
            ))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'文件处理失败: {str(e)}'))
