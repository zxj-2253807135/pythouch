import os
os.environ['YOLO_CONFIG_DIR'] = 'c:/Users/asus/Desktop/pytorch'

from flask import Flask, request, jsonify, render_template
import cv2
import numpy as np
from ultralytics import YOLO
from PIL import Image
import io

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

model = None
model_names = []

def load_model(model_path):
    global model, model_names
    try:
        model = YOLO(model_path)
        model_names = model.names
        return True
    except Exception as e:
        print(f"Model load error: {e}")
        return False

load_model('yolov8n.pt')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/detect', methods=['POST'])
def detect():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    try:
        img = Image.open(file.stream).convert('RGB')
        img_np = np.array(img)
        img_np = cv2.cvtColor(img_np, cv2.COLOR_RGB2BGR)
        
        results = model(img_np)
        
        detections = []
        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                conf = box.conf[0].item()
                cls = int(box.cls[0].item())
                name = model_names[cls] if cls < len(model_names) else f'class_{cls}'
                
                detections.append({
                    'x1': float(x1),
                    'y1': float(y1),
                    'x2': float(x2),
                    'y2': float(y2),
                    'confidence': float(conf),
                    'class_id': cls,
                    'class_name': name
                })
        
        return jsonify({
            'success': True,
            'detections': detections,
            'width': img_np.shape[1],
            'height': img_np.shape[0]
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/load_model', methods=['POST'])
def load_model_api():
    if 'model_file' not in request.files:
        return jsonify({'error': 'No model file uploaded'}), 400
    
    file = request.files['model_file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    try:
        model_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(model_path)
        
        if load_model(model_path):
            return jsonify({
                'success': True,
                'message': f'Model {file.filename} loaded successfully',
                'classes': list(model_names.values())
            })
        else:
            os.remove(model_path)
            return jsonify({'error': 'Failed to load model'}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/model_info', methods=['GET'])
def model_info():
    return jsonify({
        'model_loaded': model is not None,
        'classes': list(model_names.values()) if model else []
    })

if __name__ == '__main__':
    import sys
    print(f"Python version: {sys.version}", flush=True)
    print(f"Model loaded: {model is not None}", flush=True)
    print(f"Number of classes: {len(model_names)}", flush=True)
    print("Starting Flask app...", flush=True)
    try:
        app.run(debug=False, host='0.0.0.0', port=5001)
    except Exception as e:
        print(f"Error running app: {e}", flush=True)
        input("Press Enter to exit...")
