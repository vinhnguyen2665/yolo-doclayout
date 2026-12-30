import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from ultralytics import YOLO




def plot_class_performance(model_path, data_yaml):
    model = YOLO(model_path)

    # Chạy validation để lấy chỉ số chi tiết từng class
    results = model.val(data=data_yaml)

    # Lấy tên các class và giá trị mAP50-95 tương ứng
    names = model.names
    map_values = results.maps  # Trả về mAP50-95 cho từng class

    # Tạo DataFrame để vẽ biểu đồ
    df = pd.DataFrame({
        'Class': [names[i] for i in range(len(map_values))],
        'mAP50-95': map_values
    }).sort_values('mAP50-95', ascending=False)

    # Vẽ biểu đồ
    plt.figure(figsize=(12, 8))
    sns.set_theme(style="whitegrid")
    ax = sns.barplot(x='mAP50-95', y='Class', data=df, palette='viridis')

    plt.title('So sánh mAP50-95 giữa các lớp (DocLayout)', fontsize=15)
    plt.xlabel('mAP50-95', fontsize=12)
    plt.ylabel('Danh sách Class', fontsize=12)

    # Hiển thị số liệu trên cột
    for p in ax.patches:
        ax.annotate(f'{p.get_width():.3f}', (p.get_width(), p.get_y() + p.get_height() / 2),
                    ha='left', va='center', xytext=(5, 0), textcoords='offset points')

    plt.tight_layout()
    plt.savefig('runs/detect/class_performance_comparison.png')
    print("--- Biểu đồ đã được lưu thành 'class_performance_comparison.png' ---")
    plt.show()


if __name__ == "__main__":
    MODEL_PATH = r'D:\0_PROJECTS\yolo-doclayout\runs\detect\train4\weights\best.pt'
    DATA_YAML = r'./datasets/data.yaml'
    plot_class_performance(MODEL_PATH, DATA_YAML)