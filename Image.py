import requests
from config import HF_API_KEY

model_id="nlpconnect/vit-gpt2-image-captioning"
API_URL = f"https://api-inference.huggingface.co/models/{model_id}"

headers = {"Authorization":f"Bearer {HF_API_KEY}"}

def caption_single_image():
    image_source = "Car.jpg"

    try:
        with open(image_source,"rb") as f:
            image_bytes = f.read()
    except Exception as e:
        print("could load the image")

    response = requests.post(API_URL,headers=headers,data=image_bytes)
    results = response.json()

    if isinstance(results,dict) and "error" in results:
        print("error", results["error"])
        return
    caption=results[0].get("generated_text","NO_CAPTION_FOUND")
    print("image",image_source)
    print("caption",caption)

def main():
    caption_single_image()

if __name__ == "__main__":
    main()

