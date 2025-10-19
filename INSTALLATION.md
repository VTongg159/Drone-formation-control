# Installation Guide

Hướng dẫn chi tiết cài đặt Drone Formation Control System.

## Yêu cầu hệ thống

- **Python**: 3.8 hoặc cao hơn
- **OS**: Linux, macOS, hoặc Windows
- **RAM**: Tối thiểu 4GB
- **GPU**: Không bắt buộc nhưng khuyến nghị cho visualization mượt

## Bước 1: Clone Repository

```bash
git clone https://github.com/yourusername/drone_formation_control.git
cd drone_formation_control
```

## Bước 2: Tạo Virtual Environment (Khuyến nghị)

### Linux/macOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

## Bước 3: Cài đặt Dependencies

### Cài đặt package chính:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Cài đặt gym-pybullet-drones:
```bash
# Clone repository
git clone https://github.com/utiasDSL/gym-pybullet-drones.git
cd gym-pybullet-drones

# Install in editable mode
pip install -e .

# Quay lại thư mục chính
cd ..
```

## Bước 4: Cài đặt Package (Optional)

Để cài đặt như một package có thể import:

```bash
pip install -e .
```

## Bước 5: Cấu hình Gemini API (Optional)

Để sử dụng tính năng AI-powered formation detection:

1. Tạo API key tại [Google AI Studio](https://makersuite.google.com/app/apikey)

2. Tạo file `.env` từ template:
```bash
cp .env.example .env
```

3. Thêm API key vào file `.env`:
```bash
GENAI_API_KEY=your_api_key_here
```

4. Load environment variables:

**Linux/macOS:**
```bash
export $(cat .env | xargs)
```

**Windows:**
```cmd
set GENAI_API_KEY=your_api_key_here
```

**Hoặc sử dụng python-dotenv:**
```bash
pip install python-dotenv
```

Sau đó thêm vào đầu `main.py`:
```python
from dotenv import load_dotenv
load_dotenv()
```

## Bước 6: Kiểm tra Installation

Chạy test để đảm bảo mọi thứ hoạt động:

```bash
python -m pytest tests/ -v
```

Hoặc chạy simulation đơn giản:

```bash
python main.py --duration_sec 10 --gui True
```

## Troubleshooting

### Lỗi: "No module named 'pybullet'"

**Giải pháp:**
```bash
pip install pybullet
```

### Lỗi: "GLFW initialization failed"

**Giải pháp (Linux):**
```bash
sudo apt-get install libglfw3 libglfw3-dev
```

**Giải pháp (macOS):**
```bash
brew install glfw
```

### Lỗi: "gym_pybullet_drones not found"

**Giải pháp:**
Đảm bảo bạn đã cài đặt gym-pybullet-drones:
```bash
cd gym-pybullet-drones
pip install -e .
cd ..
```

### Lỗi: PyBullet crashes hoặc không hiển thị GUI

**Giải pháp:**
1. Update graphics drivers
2. Hoặc chạy ở chế độ headless:
```bash
python main.py --gui False
```

### Lỗi: "GENAI_API_KEY not set"

**Không phải lỗi nghiêm trọng.** Hệ thống sẽ tự động sử dụng fallback mode với keyword-based detection.

Để sử dụng AI features, thiết lập API key theo Bước 5.

## Cài đặt cho Development

Nếu bạn muốn contribute hoặc develop:

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Install pre-commit hooks (optional)
pip install pre-commit
pre-commit install

# Install additional tools
pip install black flake8 mypy
```

## Kiểm tra Version

```python
python -c "import pybullet; print(pybullet.__version__)"
python -c "import numpy; print(numpy.__version__)"
python -c "import google.generativeai; print('Gemini OK')"
```

## Uninstall

```bash
pip uninstall drone-formation-control
pip uninstall -r requirements.txt
```

## Hỗ trợ

Nếu gặp vấn đề, vui lòng:
1. Kiểm tra [Issues](https://github.com/yourusername/drone_formation_control/issues)
2. Tạo issue mới với thông tin chi tiết
3. Liên hệ qua email

## Next Steps

Sau khi cài đặt thành công:
- Đọc [README.md](README.md) để hiểu cách sử dụng
- Xem [examples/](examples/) để tham khảo
- Chạy `python main.py --help` để xem các options
