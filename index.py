"""
FastAPI 占位入口，用于通过 Vercel 的 FastAPI 框架检测。

实际业务流量通过 vercel.json 的 rewrites 转发到 `/api/index`（Serverless Function）。
此文件仅用于让 Vercel 构建顺利通过，不承担业务逻辑。
"""
from fastapi import FastAPI

app = FastAPI(title="cursorweb2api placeholder")


@app.get("/health")
def health():
    return {"status": "ok", "via": "fastapi-placeholder", "route": "/api/index"}

