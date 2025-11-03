<template>
  <div class="statistics-chart">
    <div ref="chartRef" style="width: 100%; height: 400px;"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, defineProps } from 'vue'
import * as echarts from 'echarts'

const props = defineProps({
  type: {
    type: String,
    required: true,
    validator: (value) => ['line', 'bar', 'pie'].includes(value)
  },
  data: {
    type: Object,
    required: true
  },
  title: {
    type: String,
    default: ''
  }
})

const chartRef = ref(null)
let chartInstance = null

const initChart = () => {
  if (!chartRef.value) return
  
  chartInstance = echarts.init(chartRef.value)
  updateChart()
}

const updateChart = () => {
  if (!chartInstance) return
  
  let option = {}
  
  if (props.type === 'line') {
    option = {
      title: { text: props.title },
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: props.data.labels
      },
      yAxis: { type: 'value' },
      series: [{
        data: props.data.values,
        type: 'line',
        smooth: true,
        itemStyle: { color: '#1890ff' }
      }]
    }
  } else if (props.type === 'bar') {
    option = {
      title: { text: props.title },
      tooltip: { trigger: 'axis' },
      xAxis: {
        type: 'category',
        data: props.data.labels
      },
      yAxis: { type: 'value' },
      series: [{
        data: props.data.values,
        type: 'bar',
        itemStyle: { color: '#1890ff' }
      }]
    }
  } else if (props.type === 'pie') {
    option = {
      title: { text: props.title },
      tooltip: { trigger: 'item' },
      series: [{
        type: 'pie',
        radius: '50%',
        data: props.data.items,
        emphasis: {
          itemStyle: {
            shadowBlur: 10,
            shadowOffsetX: 0,
            shadowColor: 'rgba(0, 0, 0, 0.5)'
          }
        }
      }]
    }
  }
  
  chartInstance.setOption(option)
}

watch(() => props.data, () => {
  updateChart()
}, { deep: true })

onMounted(() => {
  initChart()
})
</script>

<style scoped lang="scss">
.statistics-chart {
  width: 100%;
}
</style>
