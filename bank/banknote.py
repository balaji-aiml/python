from pydantic import BaseModel, Field
class Banknote(BaseModel):
    variance:float
    skewness:float
    curtosis:float
    entropy:float
        