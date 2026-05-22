from confluent_kafka import Producer
import json
from parsing import get_conference_data
import sys

producer_config = {
    'bootstrap.servers': 'kafka:9092',
    'client.id': 'parsing-producer'
}

producer = Producer(producer_config)

def delivery_report(err, msg):
    if err is not None:
        print('Message delivery failed: {}, {}'.format(err, msg))
    else:
        print('Message delivered to {} [{}]'.format(msg.topic(), msg.partition()))

if len(sys.argv) > 1:
    data = get_conference_data(sys.argv[1])
else:
    raise Exception('Please provide a conference name')

for conference in data:
    producer.produce(
        topic='conferences',
        key='conference.parsed',
        value=json.dumps(conference),
        callback=delivery_report
    )

producer.flush()