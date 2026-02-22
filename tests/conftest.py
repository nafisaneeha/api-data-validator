import sys
import os

# Add the project root folder to Python path so tests can import modules like validator.py
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))