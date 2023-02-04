from pathlib import Path
from unittest import TestCase

from icarttparser import ICARTT


class Tests(TestCase):
    def test_2_1_1(self):
        # test file name characters
        assert ICARTT.section_2_1_1(Path('aA1_.-')) == True
        assert ICARTT.section_2_1_1(Path('~aA')) == False
        
        # check name length
        assert ICARTT.section_2_1_1(Path("A"*100)) == True
        assert ICARTT.section_2_1_1(Path("A"*127)) == True
        assert ICARTT.section_2_1_1(Path("A"*128)) == False