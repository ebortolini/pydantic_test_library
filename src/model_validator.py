from typing import Type, TypeVar

from approvaltests import DiffReporter, Namer, Options, verify_as_json
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)

class ModelValidator:
    def __init__(self, namer: Namer):
        self.namer = namer

    def validate(self,model_cls: Type[T], json: str):
        expected = model_cls.model_validate(json).model_dump()

        opts = Options().with_namer(namer=self.namer).with_reporter(DiffReporter())
        
        verify_as_json(expected, options=opts, )