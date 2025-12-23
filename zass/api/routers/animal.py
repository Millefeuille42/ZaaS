from collections.abc import Sequence

from fastapi import APIRouter, Body, HTTPException, Query
from starlette.responses import PlainTextResponse

from zass.services import animal as svc

from typing import Annotated

router = APIRouter(prefix="/animal")


@router.get("/", response_model=Sequence[str])
def list_animals(
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
):
    return svc.list_animals(offset, limit)


@router.post("/{animal}", response_class=PlainTextResponse)
def translate(animal: str, data: bytes = Body(..., media_type="text/plain")):
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as e:
        raise HTTPException(status_code=400, detail="Invalid text encoding") from e

    if not svc.is_valid_animal(animal):
        raise HTTPException(status_code=404, detail="Animal not found")

    return svc.run_animal(animal, text)
