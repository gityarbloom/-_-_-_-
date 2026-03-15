from redis_model import RedisQueueAndCache
from kafka_model import KafkaProdConsum
import os



kafka_boots_etc = os.getenv("kafka_boots_etc")

prod_config = {"bootstrap.servers": kafka_boots_etc}
consum_config = {
    "bootstrap.servers": kafka_boots_etc,
    "group.id": "metadata_group",
    "session.timeout.ms": 6000,
    "auto.offset.reset": "earliest",
    "allow.auto.create.topics": False
}



def play_svc_b(queue_name: str):

    redis = RedisQueueAndCache()
    kafka = KafkaProdConsum(prod_config, consum_config)
    count = 0

    for not_data in redis.redis_queue_pull(queue_name):
        count += 1
        kafka.publish_to_kafka(queue_name, not_data, count)
    return "Success!"