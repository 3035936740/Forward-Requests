import base64
import httpx, logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import Response

# 定义 FastAPI 实例
@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

Router = FastAPI(lifespan=lifespan)
    
# 转发请求
@Router.post("/getforward")
async def getforard(request: Request):
    # 获取请求体并解析为 JSON
    body = await request.json()  # 解析请求体为字典（JSON）
    
    callb64 = ''
    
    if "call" in body:
        callb64 = body["call"]
    else:
        raise HTTPException(status_code=400, detail=f"missing request parameter call")
    
    try:
        # 解码 base64 字符串
        call = base64.b64decode(callb64).decode()
        logging.info(f"Decoded call: {call}")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error decoding 'call': {str(e)}")
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(call)

            # 获取目标服务器的响应内容
            response_data = await response.aread()  # 使用 aread() 获取内容
            response_headers = response.headers
            status_code = response.status_code
    except httpx.RequestError as e:
        raise HTTPException(status_code=500, detail=f"Request error: {str(e)}")
    
    # 使用 'Content-Length' 来处理响应体大小
    return Response(content=response_data, status_code=status_code, headers=response_headers)
