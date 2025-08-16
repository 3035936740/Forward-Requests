from router import Router as app
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from config import *

if __name__ == "__main__":
    uvicorn.run(APP, host=HOST, port=PORT, log_level=LOGLEVEL, reload=DEBUG)