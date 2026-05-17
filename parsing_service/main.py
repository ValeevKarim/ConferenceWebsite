from confluent_kafka import Producer
import json
import parsing

producer_config = {
    'bootstrap.servers': 'kafka:9092',
    'client.id': 'python-producer'
}

producer = Producer(producer_config)

def delivery_report(err, msg):
    if err is not None:
        print('Message delivery failed: {}, {}'.format(err, msg))
    else:
        print('Message delivered to {} [{}]'.format(msg.topic(), msg.partition()))

for conference in parsing.data:
    producer.produce(
        topic='conferences',
        key=conference['name'],
        value=json.dumps(conference),
        callback=delivery_report
    )

producer.flush()