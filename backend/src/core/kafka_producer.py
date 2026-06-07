from aiokafka import AIOKafkaProducer
import json
import logging
from src.config.settings import settings

class KafkaProducer:
    def __init__(self):
        self.producer = None

    async def start(self):
        try:
            self.producer = AIOKafkaProducer(
                bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
                value_serializer=lambda v: json.dumps(v).encode('utf-8')
            )
            await self.producer.start()
            logging.info("Kafka Producer started successfully")
        except Exception as e:
            logging.error(f"Failed to start Kafka Producer: {e}")

    async def stop(self):
        if self.producer:
            await self.producer.stop()

    async def send_event(self, topic: str, message: dict):
        if not self.producer:
            return
        try:
            await self.producer.send_and_wait(topic, message)
        except Exception as e:
            logging.error(f"Failed to send Kafka message to {topic}: {e}")

kafka_producer = KafkaProducer()
