from regex import Regex


def parse_time(input):
    pattern = r"(\d{1,2}):(\d{2})(AM|PM)?";
    match = Regex(pattern).match(input);
    if match:
        hour = int(match.group(1));
        minute = int(match.group(2));
        ampm = match.group(3);
        print("Hour: " + str(hour));
        print("Minute: " + str(minute));
        print("AM/PM: " + str(ampm));
        return hour * 60 + minute + (720 if ampm == "PM" and hour != 12 else 0);
    return None;


def main():
    input1 = "12:30PM";
    input2 = "1:45AM";
    input3 = "23:59";
    input4 = "7:02";
    print(parse_time(input1));
    print(parse_time(input2));
    print(parse_time(input3));
    print(parse_time(input4));

if __name__ == "__main__":  main();



