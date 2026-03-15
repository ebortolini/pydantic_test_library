
from pathlib import Path
from examples.contracts.user import User
from src.file_name_template import DefaultFileTemplate
from src.default_namer import DefaultNamer
from src.model_validator import ModelValidator

import pytest
import json

def load_contract(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def test_contract_file_validates():
    root = Path(__file__).resolve().parents[0]
    df = DefaultFileTemplate(str(root))
    dn = DefaultNamer(df)
    dn.set_extension(".json")
    mv = ModelValidator(dn)

    mv.validate(User, load_contract(Path(f"{root}/contracts/user.json")))


    print(df.format_filename("approved"))
    print(df.format_filename("received"))

    
    
    
    print(dn.get_approved_filename())
    print(dn.get_received_filename())

   



