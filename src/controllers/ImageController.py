from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal

class ImageController(BaseController):

    def __init__(self):
        super().__init__()
        self.mb_to_bytes = int(1000000)

    def validate_image(self, file: UploadFile):
        
        if file.content_type not in self.app_settings.IMAGE_ALLOWED_TYPES:
            return False, ResponseSignal.IMAGE_TYPE_NOT_SUPPORTED

        if file.size is None or file.size > self.app_settings.MAX_IMAGE_SIZE_MB * self.mb_to_bytes:
            return False, ResponseSignal.IMAGE_SIZE_EXCEEDED

        return True, ResponseSignal.IMAGE_VALIDATED_SUCCESS

