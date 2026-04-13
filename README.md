A simple Message Broker practice repo for RabbitMQ

Message brokers like RabbitMQ tend to save the messages in a queue. In that case, there is a risk for the system to
read the same messages several times.

This feature might be useful in cases when you need to restore the history of the messages.

There are 2 methods of clearing the messages from the queue:

1) acknowledge attribute for the consumer
- basically, after receiving the message, you acknowledge that you received it - rabbitMQ eraises it - you do your staff with this
acknowledged message.

--> adding  auto_ack=True to the basic_consume as a parameter

- It is not the best option, because it assumes that the message will be processed successfully.
- Let's consider the case when the message contains a critical error (e.g. 123/0) --> consumer acknowledges it -- rabbitMQ eraises it
-- you raise an error from the message -- the message is no longer in the queue and you cannot proceed an operations with it anymore (it is lost)


2) Adding the message acknowledger at the end of the callback function 