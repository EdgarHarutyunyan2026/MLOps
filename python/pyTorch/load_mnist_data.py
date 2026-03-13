import os
import torchvision
from PIL import Image

# Скачиваем MNIST
train_dataset = torchvision.datasets.MNIST(
    root="./data",
    train=True,
    download=True
)

test_dataset = torchvision.datasets.MNIST(
    root="./data",
    train=False,
    download=True
)


def save_dataset(dataset, output_dir):

    # создаём папки классов
    for i in range(10):
        os.makedirs(f"{output_dir}/class{i}", exist_ok=True)

    # сохраняем изображения
    for i in range(len(dataset)):
        img, label = dataset[i]

        filename = f"{output_dir}/class{label}/{i}.png"
        img.save(filename)

        if i % 1000 == 0:
            print("saved", i)


save_dataset(train_dataset, "./mnist/training")
save_dataset(test_dataset, "./mnist/testing")