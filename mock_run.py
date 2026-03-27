import sys
from unittest.mock import MagicMock
class SessionState(dict):
    def __getattr__(self, name):
        if name in self:
            return self[name]
        return None
    def __setattr__(self, name, value):
        self[name] = value

class MockStreamlit(MagicMock):
    session_state = SessionState()

sys.modules['streamlit'] = MockStreamlit()
import app4
print("Success")
