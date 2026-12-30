"""Concrete CRUD handlers for common file formats."""

from .html_crud import HTMLCrud
from .json_crud import JSONCrud
from .pkl_crud import PKLCrud
from .txt_crud import TXTCrud

__all__ = ["HTMLCrud", "JSONCrud", "PKLCrud", "TXTCrud"]