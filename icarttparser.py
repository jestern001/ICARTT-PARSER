from dataclasses import dataclass
import logging
from pathlib import Path
import string
from typing import List


@dataclass
class Variable:
    short_name: str
    standard_name: str


class ICARTT:
    @classmethod
    def check(cls, file_path: Path) -> bool:
        # test section 2.1.1
        cls.check_file_name(file_path.name)
        variables = cls.get_variables(file_path)
        for variable in variables:
            cls.check_variable_short_name(variable.short_name)
            cls.check_variable_standard_name(variable.standard_name)
    
    @staticmethod
    def get_variables(file_path: Path) -> List[Variable]:
        return []
    
    @staticmethod
    def _verify_string(string_to_check: str, acceptable_characters: str, max_length: int = 0):
        for char in string_to_check:
            if char not in acceptable_characters:
                logging.warn(f"'{char}' in {string_to_check} is not an acceptable charcter")
                return False
        
        if max_length:
            if len(string_to_check) > max_length:
                logging.warn(f"{string_to_check} is more than {max_length} characters")
                return False

    @classmethod
    def check_file_name(cls, file_name: str) -> bool:
        acceptable_characters = string.ascii_letters + string.digits + "_.-"
        return cls._verify_string(file_name, acceptable_characters, 127)
    
    @classmethod
    def check_variable_short_name(cls, variable_name: str):
        acceptable_characters = string.ascii_letters + string.digits + "_"
        return cls._verify_string(variable_name, acceptable_characters, 31)
    
    @classmethod
    def check_variable_standard_name(cls, variable_name: str):
        acceptable_characters = string.ascii_letters + string.digits + "_"
        return cls._verify_string(variable_name, acceptable_characters, 31)
    
    classmethod
    def _check_data_characters(cls, data: str):
        acceptable_characters = string.digits + "_+-.^, "
        return cls._verify_string(data, acceptable_characters)

        

