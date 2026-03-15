from typing import Self

from approvaltests import Namer, Optional, override

from src.file_name_template import FileTemplate
from src.file_name_template import DefaultFileTemplate



class DefaultNamer(Namer):
    def __init__(self, file_template: FileTemplate):
        self.file_template = file_template
    
    @classmethod
    def create(cls, target_folder_path: str) -> Self:
        instance = cls(DefaultFileTemplate(target_folder_path))
        instance.set_extension(".json")
        return instance

    def set_extension(self, extension_with_dot: str) -> None:
        self.file_template.set_extension(extension_with_dot)

    @override
    def get_received_filename(self, base: Optional[str] = None) -> str:
        return self.file_template.format_filename(self.RECEIVED_WITHOUT_DOT)

    @override
    def get_approved_filename(self, base: Optional[str] = None) -> str:
        return self.file_template.format_filename(self.APPROVED_WITHOUT_DOT)
