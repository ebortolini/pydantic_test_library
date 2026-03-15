
from pathlib import Path
from examples.contracts.user import User
from src.file_name_template import DefaultFileTemplate
from src.default_namer import DefaultNamer
from src.model_validator import ModelValidator

import pytest
import json

def load_contract(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def get_current_folder_full_path():
    return Path(__file__).resolve().parents[0]


def test_contract_file_validates():
    root = get_current_folder_full_path()
    mv = ModelValidator(DefaultNamer.create(str(root)))
    mv.validate(User, load_contract(Path(f"{root}/contracts/user.json")))

   



