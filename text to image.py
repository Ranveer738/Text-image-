from huggingface_hub import InferenceClient
from PIL import Image
from io import BytesIO
from config import HF_API_KEY
from datetime import datetime


MODELS=[
    
"ByteDance/SDXL-Lightning",

"stabilityai/stable-diffusion-xl-base-1.0",

"stabilityai/sdxl-turbo",

"runwayml/stable-diffusion-v1-5", # Fallback 2
]
client=InferenceClient(api_key=HF_API_KEY)
print("that primary model ",MODELS[0])
print("Type q to exit")
while True:
    prompt=input("Enter a prompt").strip().lower()
    if prompt=='q':
        break
    if not prompt:
        continue
    print("generating.....")
    image=None
    for i in MODELS:
        try:
            image=client.text_to_image(
                prompt,model=i
            )
            break
        except Exception:
            print(f"exectuing next....")
            continue
    if image:
        t=datetime.now().strftime("%H:%M")
        file=f"generated_{t}.png"
        image.save(file)
        print("Success,Image saved ")
        image.show()
    else:
        print("All models failed")
print("Done")
        
