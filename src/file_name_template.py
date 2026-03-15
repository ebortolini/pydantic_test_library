from abc import ABC, abstractmethod
from pathlib import Path

from approvaltests import StackFrameNamer

class DefaultTemplateFields:
    test_file_name = "test_file_name"
    test_case_name = "test_case_name"
    file_extension = "file_extension"

class FileTemplate(ABC):
    @abstractmethod
    def format_filename(self, approved_or_received: str) -> str:
        pass

    @abstractmethod
    def set_extension(self, extension_with_dot: str) -> None:
        pass


class DefaultFileTemplate(FileTemplate):
    def __init__(self, root_folder_path: str):
        file_name = "{test_file_name}.{test_case_name}.{file_extension}"
        self.template = str(Path(f"{root_folder_path}/verify") / file_name)
        self.namer_parts = StackFrameNamer()

    def set_extension(self, extension_with_dot: str) -> None:
        self.namer_parts.set_extension(extension_with_dot)

    def format_filename(self, approved_or_received: str) -> str:
         return self.template.format_map(
            {
                DefaultTemplateFields.test_file_name: self.namer_parts.get_class_name(),
                DefaultTemplateFields.test_case_name: 
                    f"{self.namer_parts.get_method_name()}.{approved_or_received}",
                DefaultTemplateFields.file_extension: self.namer_parts.get_extension_without_dot(),
            }
        )
