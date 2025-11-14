from fastapi import FastAPI, UploadFile, File
import requests
import base64

app = FastAPI()

@app.post("/caption/")
async def caption_image(file: UploadFile = File(...)):
    # Read the image file bytes
    image_bytes = await file.read()
    
    # Convert image bytes to base64
    image_base64 = base64.b64encode(image_bytes).decode("utf-8")  # Proper base64 encoding

    try:
        # Make a POST request to the external API to generate a caption
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llava",  # You can change the model if necessary
                "prompt": "Describe the image in one sentence.",
                "images": [image_base64],
                "stream": False
            }
        )
        
        # Check if the external API responded successfully
        response.raise_for_status()  # Will raise an error for 4xx/5xx responses

        result = response.json()  # Assuming the API returns a JSON response
        caption = result.get("response", "No caption returned.")  # Fallback in case the key is missing
        return {"caption": caption.strip()}  # Remove any extra spaces or newlines
    
    except requests.exceptions.RequestException as e:
        # Handle exceptions (network issues, timeouts, etc.)
        return {"error": f"An error occurred while contacting the captioning API: {str(e)}"}

