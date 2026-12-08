
def count_bytes(message):
    return len(message.encode('utf-8'))

def count_characters(message):
    return len(message)

def can_be_sent_as_sms(message):
    return count_bytes(message) <= 160

def is_tweetable(message):
    return count_characters(message) <= 140

def calculate_cost(msg):
    total_cost = 0

    if can_be_sent_as_sms(msg):
        total_cost += 11
        if is_tweetable(msg):
            # 13 minus the 11 already spent
            total_cost += 2
    elif is_tweetable(msg):
        total_cost += 7

    return total_cost

def calculate_total_cost(msgs):
    return sum(calculate_cost(msg) for msg in msgs)

with open("test_input.txt", "r") as file:
    test_input = file.read().splitlines()

assert calculate_total_cost(test_input) == 31

with open("real_input.txt", "r") as file:
    messages = file.read().splitlines()

print(f"Total cost: {calculate_total_cost(messages)}")
