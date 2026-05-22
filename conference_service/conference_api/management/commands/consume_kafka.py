import json

from confluent_kafka import Consumer, KafkaError, Producer
from django.core.management.base import BaseCommand

from conference_api.models import Conference


def delivery_report(err, msg):
    if err is not None:
        print('Message delivery failed: {}, {}'.format(err, msg))
    else:
        print('Message delivered to {} [{}]'.format(msg.topic(), msg.partition()))


class Command(BaseCommand):
    help = 'consume kafka topic'

    consumer_config = {
        'bootstrap.servers': 'kafka:9092',
        'group.id': 'conference-consumer',
        'auto.offset.reset': 'earliest',
        'enable.auto.commit': True,
        'auto.commit.interval.ms': 5000,
    }

    producer_config = {
        'bootstrap.servers': 'kafka:9092',
        'client.id': 'conference-producer',
    }

    def handle(self, *args, **options):
        consumer = Consumer(self.consumer_config)
        producer = Producer(self.producer_config)
        consumer.subscribe(['conferences'])
        try:
            while True:
                msg = consumer.poll(timeout=0.5)

                if msg is None:
                    continue
                if msg.error():
                    if msg.error().code() == KafkaError._PARTITION_EOF:
                        print(msg.error())
                    continue

                event_type = msg.key().decode() if msg.key() else ''
                if event_type != 'conference.parsed':
                    continue

                conference = json.loads(msg.value().decode('utf-8'))
                obj, created = Conference.objects.get_or_create(
                    name=conference['name'],
                    defaults={
                        'date': conference['date'],
                        'place': conference['place'],
                        'deadline': conference['deadline'],
                    },
                )

                if created:
                    producer.produce(
                        topic='conferences',
                        key='conference.created',
                        value=json.dumps({
                            'conference_id': obj.id,
                            'deadline': obj.deadline,
                        }),
                        callback=delivery_report,
                    )
                    producer.flush()

                print(obj, created)
        finally:
            consumer.close()
