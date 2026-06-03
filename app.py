from flask import Flask, render_template, request
import os
app = Flask(__name__)

# Route chính (Trang chủ)
@app.route('/')
def home():
    # Flask sẽ tự tìm file này trong thư mục 'templates'
    nameme = "Khánh Dev"
    return render_template('index.html', name=nameme)

# Route phụ (Trang DevOps)
@app.route('/devops', methods=['GET', 'POST'])
def trang_devops():
    status = "Đang bảo trì"
    nhiet_do = None

    if request.method == 'POST':
        nhiet_do = request.form.get('temp')  # Lấy giá trị nhiệt độ từ form

        if nhiet_do:
            try:
                nhiet_do = int(nhiet_do)
                if nhiet_do > 35:
                    status = "Nhiệt độ quá cao!"
                else:
                    status = "Nhiệt độ bình thường."
            except ValueError:
                status = "Vui lòng nhập một giá trị hợp lệ cho nhiệt độ."

    return render_template('devops.html', trang_thai=status, temp=nhiet_do)

# Route phụ (Trang Giới thiệu)
@app.route('/about')
def about():
    return render_template('Gioi_thieu.html') 

# Route phụ (Trang Danh sách Server)
@app.route('/servers')
def danh_sach_server():
    danh_sach = [
        {"ten": "Server Web", "ip": "192.168.1.1", "status": "Online"},
        {"ten": "Server Database", "ip": "192.168.1.2", "status": "Offline"},
        {"ten": "Server Backup", "ip": "192.168.1.3", "status": "Online"}
    ]
    return render_template('servers.html', servers=danh_sach)

@app.route('/services')
def services():
    dich_vu = [
        {"ten": "Web Server", "port": 80, "status": "Online"},
        {"ten": "Database", "port": 3306, "status": "Offline"},
        {"ten": "Cache", "port": 6379, "status": "Online"}
    ]

    online_count = sum(1 for s in dich_vu if s["status"] == "Online")
    return render_template('dich_vu.html', services=dich_vu, online_count=online_count)

@app.route('/logs')
def logs():
    logs = ["User Khanh logged in", "Server restarted", "Backup completed"]
    return render_template('logs.html', logs=logs)

@app.route('/read-file')
def read_file():
    duong_dan = "E:/VS code/Du_an_1/My_First_Web/test_log.txt"
    if os.path.exists(duong_dan):
        with open(duong_dan, "r", encoding="utf-8") as f:
            noi_dung = f.read()
    else:
        noi_dung = "File không tồn tại!"

    return render_template('read.html', content=noi_dung)

@app.route('/write-file', methods=['GET', 'POST'])
def write_log():
    thong_bao = ""
    if request.method == 'POST':
        noi_dung_moi = request.form.get('log_content')
        duong_dan = "E:/VS code/Du_an_1/My_First_Web/test_log.txt"
# Mở file với chế độ "a" (Append - Viết tiếp vào cuối file)
        if noi_dung_moi and noi_dung_moi.strip():  # Kiểm tra nếu nội dung không rỗng
            with open(duong_dan, "a", encoding="utf-8") as f:
                f.write(noi_dung_moi + "\n")
            thong_bao = "Đã ghi log thành công!"
            loai = "success"
        else:
            thong_bao = "Vui lòng nhập nội dung!"
            loai = "error"
    return render_template('write.html', message=thong_bao, loai=loai)

if __name__ == '__main__':
    # Chạy server ở chế độ debug để tự cập nhật khi sửa code
    print(app.url_map)
    app.run(debug=True)

