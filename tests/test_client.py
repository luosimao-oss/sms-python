import unittest
from unittest.mock import MagicMock
from luosimao.client import LuosimaoClient
from luosimao.exceptions import LuosimaoException, ErrorCode


class TestLuosimaoClient(unittest.TestCase):

    def setUp(self):
        # We can pass raw api key without "key-" prefix
        self.api_key = "test_api_key_123"
        self.mock_session = MagicMock()
        self.client = LuosimaoClient(api_key=self.api_key, session=self.mock_session)

    def test_signature_encapsulation(self):
        """Test that the API key is properly prefixed with 'key-'."""
        # Setup Client with raw key
        client1 = LuosimaoClient(api_key="123456")
        self.assertEqual(client1.api_key, "key-123456")
        
        # Setup Client with prefixed key
        client2 = LuosimaoClient(api_key="key-123456")
        self.assertEqual(client2.api_key, "key-123456")
        
        # Basic Auth Check
        self.assertEqual(client1.session.auth.username, "api")
        self.assertEqual(client1.session.auth.password, "key-123456")

    def test_send_sms_success(self):
        """Test successful single SMS sending."""
        # Mock API response
        mock_response = MagicMock()
        mock_response.json.return_value = {"error": 0, "msg": "ok", "batch_id": "test-batch-id"}
        mock_response.raise_for_status.return_value = None
        self.mock_session.post.return_value = mock_response

        # Execute
        result = self.client.send_sms(mobile="13712345678", message="验证码：1234【公司名称】")

        # Assertions
        self.mock_session.post.assert_called_once_with(
            "https://sms-api.luosimao.com/v1/send.json",
            data={"mobile": "13712345678", "message": "验证码：1234【公司名称】"},
            timeout=10
        )
        self.assertEqual(result["error"], 0)
        self.assertEqual(result["msg"], "ok")

    def test_send_batch_sms_success(self):
        """Test successful batch SMS sending."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"error": 0, "msg": "ok", "batch_id": "test-batch-id-2"}
        mock_response.raise_for_status.return_value = None
        self.mock_session.post.return_value = mock_response

        mobiles = ["13712345678", "13812345678"]
        result = self.client.send_batch_sms(mobile_list=mobiles, message="测试群发【公司名称】", time="2026-04-01 12:30:00")

        self.mock_session.post.assert_called_once_with(
            "https://sms-api.luosimao.com/v1/send_batch.json",
            data={
                "mobile_list": "13712345678,13812345678",
                "message": "测试群发【公司名称】",
                "time": "2026-04-01 12:30:00"
            },
            timeout=10
        )
        self.assertEqual(result["error"], 0)

    def test_get_status_success(self):
        """Test successful status/balance query."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"error": 0, "deposit": 1000}
        mock_response.raise_for_status.return_value = None
        self.mock_session.get.return_value = mock_response

        result = self.client.get_status()

        self.mock_session.get.assert_called_once_with("https://sms-api.luosimao.com/v1/status.json", timeout=10)
        self.assertEqual(result["deposit"], 1000)

    def test_api_error_handling(self):
        """Test that API errors are raised correctly using the exception class."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "error": -31,
            "msg": "短信内容存在敏感词",
            "hit": "测试敏感词"
        }
        mock_response.raise_for_status.return_value = None
        self.mock_session.post.return_value = mock_response

        with self.assertRaises(LuosimaoException) as context:
            self.client.send_sms(mobile="13712345678", message="含有测试敏感词的内容【公司名称】")

        # Validate Exception details
        exc = context.exception
        self.assertEqual(exc.code, ErrorCode.SENSITIVE_WORD)
        self.assertEqual(exc.message, "短信内容存在敏感词")
        self.assertEqual(exc.hit, "测试敏感词")
        self.assertIn("hit sensitive word: 测试敏感词", str(exc))

    def test_client_context_manager(self):
        """Test the context manager cleanly closes the session."""
        with LuosimaoClient(api_key="123") as client:
            self.assertIsNotNone(client.session)
            session_mock = MagicMock()
            client.session = session_mock
            
        session_mock.close.assert_called_once()

if __name__ == "__main__":
    unittest.main()
