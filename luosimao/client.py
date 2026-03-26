import logging
import requests
from requests.auth import HTTPBasicAuth
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import List, Dict, Any, Optional

from .exceptions import ErrorCode, LuosimaoException


logger = logging.getLogger(__name__)


class LuosimaoClient:
    """
    Client for interacting with the Luosimao SMS API.
    
    Provides methods for sending single SMS, batch SMS, and querying balance.
    Features automatic retries for network issues and automatic API key signature encapsulation.
    """
    
    # Standard Luosimao SMS API endpoint
    BASE_URL = "https://sms-api.luosimao.com/v1/"

    def __init__(
        self, 
        api_key: str, 
        timeout: int = 10, 
        max_retries: int = 3,
        backoff_factor: float = 0.5,
        session: Optional[requests.Session] = None
    ):
        """
        Initialize the Luosimao SMS API Client.
        
        Args:
            api_key (str): Your API key from Luosimao. Can include or omit the 'key-' prefix.
            timeout (int): Request timeout in seconds.
            max_retries (int): Number of times to retry failed requests due to network issues.
            backoff_factor (float): The backoff factor to apply between attempts.
            session (requests.Session, optional): An optional requests session object to use.
        """
        # Encapsulate signature: Automatically add 'key-' prefix if not present
        if not api_key.startswith("key-"):
            api_key = f"key-{api_key}"
            
        self.api_key = api_key
        self.timeout = timeout
        
        # Setup requests session with Basic Auth
        if session is not None:
            self.session = session
        else:
            self.session = requests.Session()
            # Configure automatic retries for network jitter
            # Retries on ConnectionErrors, Timeout, and specific HTTP status codes
            retry_strategy = Retry(
                total=max_retries,
                backoff_factor=backoff_factor,
                status_forcelist=[429, 500, 502, 503, 504],
                allowed_methods=["GET", "POST"]
            )
            adapter = HTTPAdapter(max_retries=retry_strategy)
            self.session.mount("http://", adapter)
            self.session.mount("https://", adapter)
            
        self.session.auth = HTTPBasicAuth("api", self.api_key)

    def __repr__(self):
        return f"<LuosimaoClient timeout={self.timeout} max_retries_configured={not hasattr(self, 'mock_session')}>"

    def _request(self, method: str, endpoint: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Internal method to make HTTP requests and handle API errors.
        """
        url = f"{self.BASE_URL}{endpoint}"
        
        try:
            if method.upper() == "POST":
                response = self.session.post(url, data=data, timeout=self.timeout)
            elif method.upper() == "GET":
                response = self.session.get(url, timeout=self.timeout)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
                
            response.raise_for_status()
            result = response.json()
            
            # Check for API-level errors
            error_code = result.get("error", 0)
            if error_code != ErrorCode.OK:
                raise LuosimaoException(
                    code=error_code,
                    message=result.get("msg", "Unknown error"),
                    hit=result.get("hit")
                )
                
            return result
            
        except requests.exceptions.RequestException as e:
            logger.exception(f"Luosimao API network request failed: {e}")
            raise

    def send_sms(self, mobile: str, message: str) -> Dict[str, Any]:
        """
        Send a single SMS message.
        
        Args:
            mobile (str): Target mobile number.
            message (str): The SMS content, including the signature (e.g., "【Company】").
            
        Returns:
            dict: The API response data.
        """
        data = {
            "mobile": mobile,
            "message": message
        }
        return self._request("POST", "send.json", data=data)

    def send_batch_sms(self, mobile_list: List[str], message: str, time: Optional[str] = None) -> Dict[str, Any]:
        """
        Send a batch SMS message.
        
        Args:
            mobile_list (list): A list of target mobile numbers.
            message (str): The SMS content, including the signature.
            time (str, optional): Scheduled sending time (format: 'YYYY-MM-DD HH:MM:SS').
            
        Returns:
            dict: The API response data.
        """
        data = {
            "mobile_list": ",".join(mobile_list),
            "message": message
        }
        if time:
            data["time"] = time
            
        return self._request("POST", "send_batch.json", data=data)

    def get_status(self) -> Dict[str, Any]:
        """
        Query the current account balance and status.
        
        Returns:
            dict: The API response containing account information.
        """
        return self._request("GET", "status.json")

    def close(self):
        """
        Close the underlying requests session.
        """
        self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
