from bing_image_downloader import downloader

foods = [
    "pizza",
    "burger",
    "french fries",
    "hot dog",
    "ice cream",
    "sushi",
    "steak",
    "salad",
    "donuts",
    "cake"
]

for food in foods:

    downloader.download(
        food,
        limit=120,
        output_dir='dataset_raw',
        adult_filter_off=True,
        force_replace=False,
        timeout=60
    )