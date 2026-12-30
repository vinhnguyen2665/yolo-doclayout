import typer
from ultralytics import YOLO


def main(
        base_model: str,
        datasets: str = "./datasets/data.yaml",
        epochs: int = 40,
        imgsz: int = 1024, # default
        batch: int = 4,
        seed: int = 42,
        mosaic: float = 1.0,  # https://docs.ultralytics.com/guides/yolo-data-augmentation/#mosaic-mosaic
        cache: str = "disk", # ram
        resume: bool = True,
):
    # try:
    #     from clearml import Task
    #
    #     Task.init(
    #         project_name=f"yolo-doclaynet-{base_model}",
    #         task_name=f"{base_model}-epochs-{epochs}-imgsz-{imgsz}-batch-{batch}",
    #     )
    # except ImportError:
    #     print("clearml not installed")
    import torch

    _device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = YOLO(base_model)
    model.train(
        data=datasets,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        seed=seed,
        mosaic=mosaic,
        device=_device,
        cache=cache,
        resume=resume
    )


if __name__ == "__main__":
    typer.run(main)
