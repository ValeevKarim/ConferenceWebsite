from django.core.management.base import BaseCommand
from confluent_kafka import Consumer, KafkaError
import json
from conference_api.models import Conference

class Command(BaseCommand):
    help = 'consume kafka topic'
    consumer_config = {
        'bootstrap.servers': 'kafka:9092',
        'group.id': 'python-consumer',
        'auto.offset.reset': 'earliest',
        'enable.auto.commit': True,
        'auto.commit.interval.ms': 5000
    }
    def handle(self, *args, **options):
        consumer = Consumer(self.consumer_config)
        consumer.subscribe(['conferences'])
        try:
            while True:
                msg = consumer.poll(timeout=0.5)
                if msg is None:
                    continue
                if msg.error():
                    if msg.error().code() == KafkaError._PARTITION_EOF:
                        print(msg.error())
                # print(f'Recieved: {msg.value().decode("utf-8")}')
                msg_in_bytes = msg.value()
                conference = json.loads(msg_in_bytes.decode('utf-8'))
                obj, created = Conference.objects.get_or_create(name=conference['name'],
                                                                defaults={"date": conference['date'],
                                                                          "place": conference['place'],
                                                                          "deadline": conference['deadline'],})
                print(obj, created)
        finally:
            consumer.close()

