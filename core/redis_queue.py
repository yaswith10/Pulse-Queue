import json
import redis

class RedisQueue:
    def __init__(self):
        self.redis = redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True
        )

    def push(self, job_id: str):
        self.redis.rpush(
            "pulsequeue:jobs",
            job_id,
        )

    def pop(self):
        return self.redis.lpop(
            "pulsequeue:jobs"
        )

    def size(self):
        return self.redis.llen("pulsequeue:jobs")