from fastapi import FastAPI, UploadFile, File
from drive_service import upload_file

app = FastAPI()


@app.post("/upload/")
async def upload_image(file: UploadFile = File(...)):

    file_data = await file.read()
    await file.close()

    file_name = file.filename
    mime_type = file.content_type

    # Subir a Drive
    url = upload_file(file_name, file_data, mime_type)
    


    return {"filename": file_name, "url": url}
