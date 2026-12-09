import os
import sqlite3
import subprocess

import pytest

import exercise3
from exercise3 import *


# bug report 1
def test_r1_average_empty_list():
    assert average([]) == 0


# bug report 2
def test_r2_first_word_empty_text():
    """Test that first_word returns "" for empty text instead of raising IndexError"""
    assert first_word("") == ""


# bug report 3
def test_r3_percent_division_by_zero():
    """Test that percent function returns 0 when total is 0, instead of raising ZeroDivisionError"""
    assert percent(5, 0) == 0
