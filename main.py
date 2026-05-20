from fastapi import FastAPI
from pydantic import BaseModel
from chaosvm import prepare
import base64


class TdcRequest(BaseModel):
    tdcBase64: str
    ip: str
    ua: str = ""
    href: str = ""
    referer: str = ""
    TDC_itoken: str = ""


app = FastAPI()


@app.post("/process")
def process_tdc(request: TdcRequest):
    window = prepare(
        base64.b64decode(request.tdcBase64).decode("utf-8"),
        request.ip,
        ua=request.ua,
        href=request.href,
        referer=request.referer,
        TDC_itoken=request.TDC_itoken,
        return_window=True,
    )
    return {"TDC_itoken": window.TDC_itoken}
