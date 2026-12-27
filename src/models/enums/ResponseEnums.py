from enum import Enum

class ResponseSignal(Enum):

    IMAGE_TYPE_NOT_SUPPORTED = "image_type_not_supported"
    IMAGE_SIZE_EXCEEDED = "image_size_exceeded"
    IMAGE_VALIDATED_SUCCESS = "image_validated_success"
    IMAGE_UPLOADED_SUCCESS = "image_uploaded_success"
