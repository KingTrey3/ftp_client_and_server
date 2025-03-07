import re

def parse_get(ftp_input):
    get_command_pattern = r"^(GET)(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    match = re.match(get_command_pattern, ftp_input)

    if match:
        pathname = match.group(3)

        return pathname, True
    else:
        return "", False