# app/sessions.py
import json
import uuid
from datetime import timedelta

class SessionManager:
    def __init__(self, redis_client, ttl_seconds: int = 604800):  # default = 7 days
        self.redis = redis_client
        self.ttl = ttl_seconds

    async def create_session(self, data: dict):
        """Create a new session in Redis"""
        session_id = str(uuid.uuid4())
        await self.redis.setex(session_id, self.ttl, json.dumps(data))
        return session_id

    async def get_session(self, session_id: str):
        """Retrieve a session by ID"""
        raw_data = await self.redis.get(session_id)
        if raw_data:
            return json.loads(raw_data)
        return None

    async def update_session(self, session_id: str, data: dict):
        """Update an existing session"""
        exists = await self.redis.exists(session_id)
        if not exists:
            return False
        await self.redis.setex(session_id, self.ttl, json.dumps(data))
        return True

    async def delete_session(self, session_id: str):
        """Delete a session"""
        await self.redis.delete(session_id)
