from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal
import re

class ImageController(BaseController):

    def __init__(self):
        super().__init__()
        self.mb_to_bytes = int(1000000)

    def create_image_id(self):
        return self.generate_random_string()

    def get_file_ext(self, file_name: str):
        ...

    def check_if_image_id_exist(self, image_id):
        image_path = self.img_dir / image_id 
        if image_path.is_file():
            return True

        return False

    async def save_image(self, file: UploadFile):
        
        if file.content_type not in self.app_settings.IMAGE_ALLOWED_TYPES:
            return False, ResponseSignal.IMAGE_TYPE_NOT_SUPPORTED, None

        if file.size is None or file.size > self.app_settings.MAX_IMAGE_SIZE_MB * self.mb_to_bytes:
            return False, ResponseSignal.IMAGE_SIZE_EXCEEDED, None 

        image_id = self.create_image_id()
        while self.check_if_image_id_exist(image_id) == True:
            image_id = self.create_image_id()

        return True, ResponseSignal.IMAGE_UPLOADED_SUCCESS, image_id

    async def delete_image(self, image_id: str):
        ...
