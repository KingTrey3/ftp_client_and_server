import re

def parse_quit(ftp_input):
    quit_command_pattern = r"^(?i:QUIT)\r\n$"

    match = re.match(quit_command_pattern, ftp_input)

    if match:
        return "", "", True
    else:
        return "", "", False

    # todo
    # check for validity of request string