from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers='kafka:9092'
)

producer.send('test-topic', b'hello world')
producer.flush()

print("Message sent")

from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'test-topic',
    bootstrap_servers='kafka:9092',
    auto_offset_reset='earliest',
    group_id='test-group'
)

for msg in consumer:
    print(msg.value)
    break