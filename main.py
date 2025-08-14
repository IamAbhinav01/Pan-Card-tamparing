from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import cv2
import shutil
import os
from skimage.metrics import structural_similarity as ssim
import imutils

app = FastAPI()

# Static & Templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

GENUINE_PATH_READ = r"E:\PAN_CARD_TAMPERING\static\uploads\original.png"
GENUINE_PATH_URL = "/static/uploads/original.png"


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/verify", response_class=HTMLResponse)
async def verify_pancard(request: Request, file: UploadFile = File(...)):
    uploaded_path = os.path.join(UPLOAD_FOLDER, "uploaded.png")
    highlighted_path = os.path.join(UPLOAD_FOLDER, "highlighted.png")
    diff_path = os.path.join(UPLOAD_FOLDER, "diff.png")

    # Save uploaded file
    with open(uploaded_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Read images
    genuine = cv2.imread(GENUINE_PATH_READ)
    uploaded = cv2.imread(uploaded_path)

    # Resize to match sizes
    genuine = cv2.resize(genuine, (250, 160))
    uploaded = cv2.resize(uploaded, (250, 160))

    # Convert to grayscale
    gray_genuine = cv2.cvtColor(genuine, cv2.COLOR_BGR2GRAY)
    gray_uploaded = cv2.cvtColor(uploaded, cv2.COLOR_BGR2GRAY)

    # Compute SSIM
    score, diff = ssim(gray_genuine, gray_uploaded, full=True)
    diff = (diff * 255).astype("uint8")

    # Threshold and find contours
    thresh = cv2.threshold(diff, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)[1]
    cnts = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cnts = imutils.grab_contours(cnts)

    # Draw rectangles on uploaded image
    for c in cnts:
        (x, y, w, h) = cv2.boundingRect(c)
        cv2.rectangle(uploaded, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # Save highlighted image and diff
    cv2.imwrite(highlighted_path, uploaded)
    cv2.imwrite(diff_path, diff)

    # Decide if original or fake
    threshold = 0.90
    status = "Original" if score >= threshold else "Fake"

    return templates.TemplateResponse(
        "result.html",
        {
            "request": request,
            "score": round(score, 4),
            "status": status,
            "genuine_url": f"/{GENUINE_PATH_URL}",
            "uploaded_url": f"/static/uploads/highlighted.png",
            "diff_url": f"/static/uploads/diff.png"
        }
    )
