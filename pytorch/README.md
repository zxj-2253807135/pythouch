# 🚀 YOLOv8 目标检测系统

基于 PyTorch 和 Flask 构建的深度学习目标检测 Web 应用，支持实时图像检测和模型管理。

## ✨ 功能特性

- 📷 **图像上传检测**：支持拖拽上传和点击上传图片
- 🎯 **实时目标检测**：使用 YOLOv8n 模型进行实时目标检测
- 📊 **结果可视化**：可视化显示检测结果，包含边界框和置信度
- 🔧 **置信度阈值调节**：可调节检测置信度阈值（0.1-0.9）
- 📦 **自定义模型加载**：支持加载自定义 YOLOv8 模型（.pt 文件）
- 📱 **响应式设计**：支持桌面和移动端访问

## 🛠️ 技术栈

- **框架**: Flask 2.0+
- **深度学习**: PyTorch + Ultralytics YOLOv8
- **图像处理**: OpenCV, Pillow
- **前端**: HTML5, CSS3, JavaScript
- **图标**: Emoji 图标

## 📁 项目结构

```
├── app.py                 # Flask 应用主入口
├── requirements.txt       # 依赖包列表
├── yolov8n.pt             # YOLOv8n 预训练模型
├── templates/             # HTML 模板目录
│   └── index.html         # 主页面模板
├── v8/                    # YOLOv8 模块目录
│   ├── classify/          # 分类模块
│   ├── detect/            # 检测模块
│   └── segment/           # 分割模块
└── uploads/               # 上传文件存储目录（自动创建）
```

## 🚀 快速开始

### 环境要求

- Python 3.7+
- PyTorch 1.7+
- CUDA（可选，用于 GPU 加速）

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行应用

```bash
python app.py
```

### 访问地址

- **主页**: http://localhost:5001
- **API文档**: http://localhost:5001/api/model_info

## 🔌 API 接口

### 获取模型信息

```
GET /api/model_info
```

**响应示例**:
```json
{
  "model_loaded": true,
  "classes": ["person", "bicycle", "car", ...]
}
```

### 目标检测

```
POST /api/detect
Content-Type: multipart/form-data
```

**请求参数**:
- `file`: 图像文件（支持 JPG, PNG, WebP）

**响应示例**:
```json
{
  "success": true,
  "detections": [
    {
      "x1": 100,
      "y1": 50,
      "x2": 200,
      "y2": 150,
      "confidence": 0.95,
      "class_id": 0,
      "class_name": "person"
    }
  ],
  "width": 640,
  "height": 480
}
```

### 加载自定义模型

```
POST /api/load_model
Content-Type: multipart/form-data
```

**请求参数**:
- `model_file`: 模型文件（.pt 格式）

**响应示例**:
```json
{
  "success": true,
  "message": "Model custom_model.pt loaded successfully",
  "classes": ["class1", "class2", ...]
}
```

## 📊 支持的检测类别

默认使用 YOLOv8n 模型，支持 COCO 数据集的 80 个类别：

| 类别组 | 示例 |
|--------|------|
| 人物 | person |
| 交通工具 | bicycle, car, motorcycle, airplane, bus, train, truck, boat |
| 动物 | bird, cat, dog, horse, sheep, cow, elephant, bear, zebra, giraffe |
| 日常物品 | backpack, umbrella, handbag, tie, suitcase, frisbee, skis, snowboard, sports ball, kite, baseball bat, baseball glove, skateboard, surfboard, tennis racket |
| 厨房用品 | bottle, wine glass, cup, fork, knife, spoon, bowl |
| 食物 | banana, apple, sandwich, orange, broccoli, carrot, hot dog, pizza, donut, cake |
| 家具 | chair, couch, potted plant, bed, dining table, toilet, tv, laptop, mouse, remote, keyboard, cell phone, microwave, oven, toaster, sink, refrigerator |
| 其他 | book, clock, vase, scissors, teddy bear, hair drier, toothbrush, traffic light, fire hydrant, stop sign, parking meter, bench |

## 📝 使用说明

1. **上传图片**: 拖拽图片到上传区域或点击选择文件
2. **调节置信度**: 使用滑块调节检测置信度阈值
3. **开始检测**: 点击「开始检测」按钮
4. **查看结果**: 检测完成后会显示带有边界框的结果图片和检测详情
5. **加载模型**: 可选择加载自定义 YOLOv8 模型

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**项目状态**: ✅ 已完成 | **最后更新**: 2024年
