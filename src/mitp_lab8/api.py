from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from mitp_lab8.converter import Unit, convert_length


class ConversionResult(BaseModel):
    value: float
    unit: Unit


app = FastAPI(title="Конвертер длины", version="1.0.0")


@app.get("/convert", summary="Перевести длину")
def convert(value: float, source: Unit, target: Unit) -> ConversionResult:
    try:
        converted = convert_length(value, source, target)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    return ConversionResult(value=converted, unit=target)
