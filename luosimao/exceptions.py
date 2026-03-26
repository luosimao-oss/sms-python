from enum import IntEnum
from typing import Optional


class ErrorCode(IntEnum):
    """
    Luosimao API Error Codes Enumeration
    """
    OK = 0
    AUTH_FAILED = -10
    API_DISABLED = -11
    BALANCE_FROZEN = -12
    INSUFFICIENT_BALANCE = -20
    EMPTY_MESSAGE = -30
    SENSITIVE_WORD = -31
    MISSING_SIGNATURE = -32
    MESSAGE_TOO_LONG = -33
    INVALID_SIGNATURE = -34
    TEST_SIGNATURE_LIMITED = -35
    INVALID_MOBILE = -40
    MOBILE_BLACKLISTED = -41
    FREQUENCY_LIMIT = -42
    IP_NOT_WHITELISTED = -50


class LuosimaoException(Exception):
    """
    Exception raised for Luosimao API errors.
    
    Attributes:
        code (int): The error code returned by the API.
        message (str): The error message.
        hit (str, optional): The sensitive word that triggered the error (if code is -31).
    """
    def __init__(self, code: int, message: str, hit: Optional[str] = None):
        self.code = code
        self.message = message
        self.hit = hit
        
        err_msg = f"[{code}] {message}"
        if hit:
            err_msg += f" (hit sensitive word: {hit})"
            
        super().__init__(err_msg)
