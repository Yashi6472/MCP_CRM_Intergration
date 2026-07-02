from pydantic import BaseModel


class Deal(BaseModel):
    id: int
    company: str
    stage: str
    amount: float