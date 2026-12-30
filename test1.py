from ultralytics import YOLO

from util import file_util

if __name__ == '__main__':
    # model = YOLO("./model/doclayout_yolo_docstructbench_imgsz1024.pt")
    # model_name = 'yolo26x.pt'
    # model_names = ['yolo26m_doclayout_best.pt', 'yolo26m_doclayout_last.pt', 'yolov8n_doclaynet.pt',
    #                'yolov11m-doclaynet.pt', 'yolo12m.pt', 'yolo12x.pt', 'yolo26m.pt', 'yolo26x.pt']
    # model_names = ['ivan_fenster_pipes_counting.pt', 'nicklai0720_pipes_counting.pt']
    model_names = ['yolo26m_doclayout_best.pt']
    # imgs = ['./images/pipe/o_d621e4aa-20210111_101851.jpg', './images/pipe/rec_e2210a57-20210111_101404.jpg']
    imgs = ['./images/construction_prices/page-1.png', './images/construction_prices/page-2.png', './images/construction_prices/page-2-crop.png']
    for model_name in model_names:
        model = YOLO(f"model/{model_name}")
        for img_path in imgs:
            f_name = file_util.get_name_without_extension(img_path)
            pred = model(img_path,
                         save=True,
                         save_crop=True,
                         project="runs/detect",
                         name=f"inference_results_{model_name}_{f_name}")
            print(len(pred))
