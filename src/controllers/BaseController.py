from helpers.config import get_settings
import os
import string
import random

class BaseController:

    def __init__(self):
        self.app_settings = get_settings()
        self.src_dir = os.path.dirname(os.path.dirname(__file__))
        self.proj_dir = os.path.dirname(self.src_dir)
        self.img_dir = os.path.join(self.proj_dir, "assets", "uploads")

    def generate_random_string(self, length: int=12):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

