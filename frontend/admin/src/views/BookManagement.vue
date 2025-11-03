<template>
  <AdminLayout>
    <div class="book-management">
      <!-- 搜索和操作栏 -->
      <el-card class="search-bar">
        <div class="search-content">
          <el-input
            v-model="booksStore.filters.search"
            placeholder="搜索书名、作者、ISBN"
            style="width: 300px"
            clearable
            @clear="handleSearch"
            @keyup.enter="handleSearch"
          >
            <template #append>
              <el-button @click="handleSearch">
                <el-icon><Search /></el-icon>
              </el-button>
            </template>
          </el-input>
          
          <div class="actions">
            <el-button type="primary" @click="showAddDialog = true">
              <el-icon><Plus /></el-icon>
              新增图书
            </el-button>
            <el-button @click="$router.push('/books/import')">
              <el-icon><Upload /></el-icon>
              批量导入
            </el-button>
          </div>
        </div>
        
        <div class="filters">
          <el-select
            v-model="booksStore.filters.category"
            placeholder="分类筛选"
            clearable
            style="width: 180px"
            @change="handleSearch"
          >
            <el-option
              v-for="opt in flatCategories"
              :key="opt.id"
              :label="opt.label"
              :value="opt.id"
            />
          </el-select>
          
          <el-select
            v-model="booksStore.filters.status"
            placeholder="状态筛选"
            clearable
            style="width: 150px"
            @change="handleSearch"
          >
            <el-option label="可借阅" value="available" />
            <el-option label="已借出" value="unavailable" />
          </el-select>
          
          <el-select
            v-model="booksStore.filters.ordering"
            placeholder="排序方式"
            style="width: 150px"
            @change="handleSearch"
          >
            <el-option label="最新添加" value="-created_at" />
            <el-option label="借阅最多" value="-borrow_count" />
            <el-option label="书名A-Z" value="title" />
          </el-select>
        </div>
      </el-card>

      <!-- 图书表格 -->
      <el-card>
        <el-table
          :data="booksStore.books"
          v-loading="booksStore.loading"
          style="width: 100%"
        >
          <el-table-column label="封面" width="80">
            <template #default="{ row }">
              <el-image
                :src="row.cover || '/placeholder-cover.jpg'"
                :alt="row.title"
                style="width: 50px; height: 70px; object-fit: cover;"
                fit="cover"
              >
                <template #error>
                  <div class="image-slot">
                    <el-icon><Picture /></el-icon>
                  </div>
                </template>
              </el-image>
            </template>
          </el-table-column>
          
          <el-table-column prop="title" label="书名" min-width="200" />
          <el-table-column prop="author" label="作者" width="120" />
          <el-table-column prop="isbn" label="ISBN" width="150" />
          <el-table-column prop="category.name" label="分类" width="100" />
          
          <el-table-column label="库存状态" width="100">
            <template #default="{ row }">
              <el-tag
                :type="row.status === 'available' ? 'success' : 'danger'"
                size="small"
              >
                {{ row.status === 'available' ? '可借阅' : '已借出' }}
              </el-tag>
            </template>
          </el-table-column>
          
          <el-table-column label="操作" width="200" fixed="right">
            <template #default="{ row }">
              <el-button
                type="primary"
                link
                size="small"
                @click="handleEdit(row)"
              >
                编辑
              </el-button>
              <el-button
                type="danger"
                link
                size="small"
                @click="handleDelete(row.id)"
              >
                删除
              </el-button>
            </template>
          </el-table-column>
        </el-table>

        <!-- 分页 -->
        <div class="pagination">
          <el-pagination
            v-model:current-page="booksStore.pagination.page"
            v-model:page-size="booksStore.pagination.page_size"
            :page-sizes="[10, 20, 50, 100]"
            :total="booksStore.total"
            layout="total, sizes, prev, pager, next, jumper"
            @size-change="handleSizeChange"
            @current-change="handleCurrentChange"
          />
        </div>
      </el-card>

      <!-- 新增/编辑对话框 -->
      <el-dialog
        v-model="showAddDialog"
        :title="editingBook ? '编辑图书' : '新增图书'"
        width="600px"
      >
        <el-form
          :model="bookForm"
          :rules="bookRules"
          ref="bookFormRef"
          label-width="80px"
        >
          <el-form-item label="书名" prop="title">
            <el-input v-model="bookForm.title" placeholder="请输入书名" />
          </el-form-item>
          
          <el-form-item label="作者" prop="author">
            <el-input v-model="bookForm.author" placeholder="请输入作者" />
          </el-form-item>
          
          <el-form-item label="ISBN" prop="isbn">
            <el-input v-model="bookForm.isbn" placeholder="请输入ISBN" />
          </el-form-item>
          
          <el-form-item label="出版社" prop="publisher">
            <el-input v-model="bookForm.publisher" placeholder="请输入出版社" />
          </el-form-item>
          
          <el-form-item label="出版年份" prop="publish_year">
            <el-input-number
              v-model="bookForm.publish_year"
              :min="1900"
              :max="new Date().getFullYear()"
              controls-position="right"
              style="width: 100%"
            />
          </el-form-item>
          
          <el-form-item label="分类" prop="category">
            <el-select v-model="bookForm.category" placeholder="请选择分类" style="width: 100%">
              <el-option
                v-for="opt in flatCategories"
                :key="opt.id"
                :label="opt.label"
                :value="opt.id"
              />
            </el-select>
          </el-form-item>
          
          <el-form-item label="库存数量" prop="stock_total">
            <el-input-number
              v-model="bookForm.stock_total"
              :min="1"
              controls-position="right"
              style="width: 100%"
            />
          </el-form-item>
          
          <el-form-item label="简介" prop="description">
            <el-input
              v-model="bookForm.description"
              type="textarea"
              :rows="3"
              placeholder="请输入图书简介"
            />
          </el-form-item>
        </el-form>
        
        <template #footer>
          <el-button @click="showAddDialog = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">保存</el-button>
        </template>
      </el-dialog>
    </div>
  </AdminLayout>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useBooksStore } from '@/stores/books'
import { ElMessage, ElMessageBox } from 'element-plus'
import AdminLayout from '@/components/layout/AdminLayout.vue'
import * as categoriesAPI from '@/api/categories'
import {
  Search,
  Plus,
  Upload,
  Picture
} from '@element-plus/icons-vue'

const booksStore = useBooksStore()
const categoriesTree = ref([])
const flatCategories = computed(() => {
  const out = []
  const walk = (nodes, prefix='') => {
    nodes.forEach(n => {
      out.push({ id: n.id, label: prefix + n.name })
      if (n.children && n.children.length) walk(n.children, prefix + '└ ')
    })
  }
  walk(categoriesTree.value)
  return out
})
const showAddDialog = ref(false)
const editingBook = ref(null)
const bookFormRef = ref()

const bookForm = reactive({
  title: '',
  author: '',
  isbn: '',
  publisher: '',
  publish_year: new Date().getFullYear(),
  category: '',
  stock_total: 1,
  description: ''
})

const bookRules = reactive({
  title: [{ required: true, message: '请输入书名', trigger: 'blur' }],
  author: [{ required: true, message: '请输入作者', trigger: 'blur' }],
  isbn: [{ required: true, message: '请输入ISBN', trigger: 'blur' }]
})

// 搜索
const handleSearch = () => {
  booksStore.pagination.page = 1
  booksStore.fetchBooks()
}

// 分页大小改变
const handleSizeChange = (size) => {
  booksStore.pagination.page_size = size
  booksStore.fetchBooks()
}

// 页码改变
const handleCurrentChange = (page) => {
  booksStore.pagination.page = page
  booksStore.fetchBooks()
}

// 编辑图书
const handleEdit = (book) => {
  editingBook.value = book
  Object.assign(bookForm, book)
  showAddDialog.value = true
}

// 删除图书
const handleDelete = async (id) => {
  try {
    await ElMessageBox.confirm('确定删除这本图书吗？', '提示', {
      type: 'warning'
    })
    
    await booksStore.deleteBook(id)
    ElMessage.success('删除成功')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

// 提交表单
const handleSubmit = async () => {
  if (!bookFormRef.value) return
  
  try {
    const valid = await bookFormRef.value.validate()
    if (!valid) return
    
    if (editingBook.value) {
      await booksStore.updateBook(editingBook.value.id, bookForm)
      ElMessage.success('更新成功')
    } else {
      await booksStore.createBook(bookForm)
      ElMessage.success('添加成功')
    }
    
    showAddDialog.value = false
    resetForm()
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '操作失败')
  }
}

// 重置表单
const resetForm = () => {
  editingBook.value = null
  Object.keys(bookForm).forEach(key => {
    if (key === 'publish_year') {
      bookForm[key] = new Date().getFullYear()
    } else if (key === 'stock_total') {
      bookForm[key] = 1
    } else {
      bookForm[key] = ''
    }
  })
}

onMounted(() => {
  booksStore.fetchBooks()
  categoriesAPI.getCategoryTree().then(res => {
    categoriesTree.value = res
  }).catch(()=>{})
})
</script>

<style scoped>
.book-management {
  max-width: 1200px;
  margin: 0 auto;
}

.search-bar {
  margin-bottom: 20px;
}

.search-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.filters {
  display: flex;
  gap: 12px;
}

.pagination {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}

.image-slot {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 50px;
  height: 70px;
  background: #f5f5f5;
  color: #999;
}

@media (max-width: 768px) {
  .search-content {
    flex-direction: column;
    gap: 12px;
  }
  
  .filters {
    flex-wrap: wrap;
  }
}
</style>
