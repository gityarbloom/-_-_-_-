import redis
import json
import os




class RedisQueueAndCache:

    def __init__(self):
        host = os.getenv("host", "localhost")
        port = os.getenv("port", "6379")
        self.r = redis.Redis(host=host, port=port, db=0, decode_responses=True)


    def redis_queue_push(self, queue, not_list: list):
        for i in range(len(not_list)):
            self.r.lpush(queue, json.dumps(not_list[i]))
            self.r.expire(queue, 600)
            counter = i+1
            print(f"Notification number {counter} pushed to redis-queue named {queue}")


    def redis_queue_pull(self, queue):
        while True:
            notification = self.r.brpop(queue, timeout=60)
            if notification:
                not_data = json.loads(notification[1])
                yield not_data


    def redis_cache_push(self, cache_key, data):
        self.r.setex(cache_key, 300, json.dumps(data))
        return f"Cache storage in Cache-Key {cache_key}"


    def redis_cache_pull(self, cache_key):
        cached_data = self.r.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        return "No cache found"