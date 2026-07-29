from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import os
import tempfile
import zipfile
import shutil
import fitz  # PyMuPDF
from PIL import Image
import base64
import io

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB
UPLOAD_FOLDER = tempfile.gettempdir()
ALLOWED_EXTENSIONS = {'pdf'}

# 預設供應商列表
SUPPLIERS = [
    "供應商A",
    "供應商B",
    "供應商C",
    "供應商D"
]

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html', suppliers=SUPPLIERS)

@app.route('/api/upload', methods=['POST'])
def upload_pdf():
    if 'file' not in request.files:
        return jsonify({'error': '未上傳檔案'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '未選擇檔案'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': '只支援PDF檔案'}), 400

    try:
        # 保存上傳的PDF
        filename = secure_filename(file.filename)
        pdf_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(pdf_path)

        # 用 PyMuPDF 轉換 PDF 為圖檔
        pdf_doc = fitz.open(pdf_path)
        images_data = []

        for page_num in range(len(pdf_doc)):
            page = pdf_doc[page_num]
            # 用 300 DPI 渲染頁面
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            
            # 轉換為 PIL Image
            img_data = pix.tobytes("ppm")
            img = Image.open(io.BytesIO(img_data))
            
            # 保存為 JPEG
            img_path = os.path.join(UPLOAD_FOLDER, f'page_{page_num}.jpg')
            img.save(img_path, 'JPEG', quality=85)

            # 轉換為 base64 用於預覽
            with open(img_path, 'rb') as img_file:
                img_base64 = base64.b64encode(img_file.read()).decode()
                images_data.append({
                    'page': page_num + 1,
                    'image': f'data:image/jpeg;base64,{img_base64}',
                    'path': img_path
                })

        pdf_doc.close()

        # 保存 session 數據
        session_id = os.path.splitext(filename)[0]

        return jsonify({
            'success': True,
            'session_id': session_id,
            'total_pages': len(images_data),
            'images': images_data
        })

    except Exception as e:
        return jsonify({'error': f'處理失敗: {str(e)}'}), 500

@app.route('/api/export', methods=['POST'])
def export_pages():
    try:
        data = request.json
        selections = data.get('selections', {})  # {supplier: [page_nums]}
        session_id = data.get('session_id')

        if not selections:
            return jsonify({'error': '未選擇任何頁面'}), 400

        # 創建臨時目錄用於壓縮
        zip_temp_dir = os.path.join(UPLOAD_FOLDER, f'export_{session_id}')
        os.makedirs(zip_temp_dir, exist_ok=True)

        # 獲取原始圖檔目錄
        source_dir = UPLOAD_FOLDER

        # 為每個供應商創建資料夾
        for supplier, pages in selections.items():
            supplier_dir = os.path.join(zip_temp_dir, supplier)
            os.makedirs(supplier_dir, exist_ok=True)

            for page_num in pages:
                src_file = os.path.join(source_dir, f'page_{page_num-1}.jpg')
                if os.path.exists(src_file):
                    dst_file = os.path.join(supplier_dir, f'page_{page_num}.jpg')
                    shutil.copy(src_file, dst_file)

        # 創建壓縮檔
        zip_path = os.path.join(UPLOAD_FOLDER, f'export_{session_id}.zip')
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(zip_temp_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, zip_temp_dir)
                    zipf.write(file_path, arcname)

        # 清理臨時目錄
        shutil.rmtree(zip_temp_dir)

        # 返回壓縮檔
        return send_file(zip_path, as_attachment=True, download_name=f'supplier_pages_{session_id}.zip')

    except Exception as e:
        return jsonify({'error': f'匯出失敗: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
