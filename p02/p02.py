
import datetime

def normalise_timezone(time: datetime.datetime):
    UTC_delta = datetime.timedelta(hours=0)
    UTC_timezone = datetime.timezone(UTC_delta, name="utc")
    return time.astimezone(UTC_timezone).isoformat()

def collect_events(event_times):
    events = {}
    for time in event_times:
        if time not in events:
            events[time] = 1
        else:
            events[time] += 1
    return events

def find_maximal_event(events):
    return max(events, key=events.get)

def run_test_input():
    with open("test_input.txt", "r") as file:
        test_input = file.read().splitlines()
        times = [datetime.datetime.fromisoformat(time) for time in test_input]
        normalised_times = [normalise_timezone(time) for time in times]
        events = collect_events(normalised_times)
        assert find_maximal_event(events) == "2019-06-05T12:15:00+00:00"

def run_real_input():
    with open("real_input.txt", "r") as file:
        input_data = file.read().splitlines()
        times = [datetime.datetime.fromisoformat(time) for time in input_data]
        normalised_times = [normalise_timezone(time) for time in times]
        events = collect_events(normalised_times)
        print(find_maximal_event(events))

run_test_input()
run_real_input()
