import logging 
from fastapi import APIRouter, UploadFile, status
from controllers import ImageController
from fastapi.responses import JSONResponse

logger = logging.getLogger('uvicorn.error')

vision_router = APIRouter(
    prefix="/api/v1/vision",
    tags=["api_v1", "vision"]
)

@vision_router.post("/upload/{image_id}")
async def upload_image(image_id: str, image: UploadFile):
    image_controller = ImageController()

    is_valid, response_signal = image_controller.validate_image(file=image)

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content = {
                "message": response_signal.value
            }
        )

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": response_signal.value}
    )
