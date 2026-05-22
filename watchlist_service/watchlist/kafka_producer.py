from confluent_kafka import Producer
import json

def delivery_report(err, msg):
    if err is not None:
        print('Message delivery failed: {}, {}'.format(err, msg))
    else:
        print('Message delivered to {} [{}]'.format(msg.topic(), msg.partition()))

def produce_message(value):
    producer_config = {
    'bootstrap.servers': 'kafka:9092',
    'client.id': 'watchlist-producer'
}
    producer = Producer(producer_config)
    producer.produce(
        topic='watchlists',
        key='watchlist.created',
        value=json.dumps(value),
        callback=delivery_report
    )
    print('sent')
    producer.flush()