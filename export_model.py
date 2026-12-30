from ultralytics import YOLO


def export_onnx_multi_platform(model_path):
    model = YOLO(model_path)

    print("--- Đang bắt đầu Export sang định dạng ONNX (Chạy được cả CPU/GPU) ---")

    # Export sang ONNX
    # simplify=True: Tối ưu hóa cấu trúc đồ thị của model
    # dynamic=True: Cho phép ảnh đầu vào có kích thước linh hoạt (không bắt buộc cố định 1024)
    path = model.export(format='onnx', imgsz=1024, simplify=True, dynamic=True)

    print(f"--- Export thành công! File lưu tại: {path} ---")

    # Lưu ý: Nếu máy đích có RTX 3060, bạn nên chạy thêm lệnh export format='engine'
    # trên chính máy đó để đạt tốc độ cao nhất (TensorRT).


if __name__ == "__main__":
    # Đường dẫn model sau khi train
    _model_path = r'D:\0_PROJECTS\yolo-doclayout\runs\detect\train4\weights\best.pt'
    export_onnx_multi_platform(_model_path)