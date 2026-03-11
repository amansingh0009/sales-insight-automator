import os
from fastapi import HTTPException, UploadFile
from starlette.status import HTTP_400_BAD_REQUEST
from slowapi import Limiter
from slowapi.util import get_remote_address

# file size validation
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", 5 * 1024 * 1024))  # 5MB default


def validate_file_size(file: UploadFile):
    # we can't know size until read; rely on header if provided
    try:
        size = int(file.headers.get("content-length", 0))
    except Exception:
        size = 0
    if size and size > MAX_FILE_SIZE:
        raise HTTPException(status_code=HTTP_400_BAD_REQUEST, detail="File too large")
    # read if unknown
    # note: upstream code reads file anyway
    return


def rate_limiter():
    limiter = Limiter(key_func=get_remote_address)
    return limiter
