import re
import sys
# Command that takes the Type and sets it to the appropriate type

def parse_ftp_input_type_code_command(ftp_input_data):
    type_code_command_pattern = r'^(?i:TYPE)\s+(A|I)\r\n$'

    match = re.match(type_code_command_pattern, ftp_input_data)

    

    if re.search(r"(?i)TYPE", ftp_input_data):
        if match:
            # type_code = match.group(1)
            if re.search(r"I", ftp_input_data):
                return True, "200 Type set to I.\r\n"
            else:
                return True, "200 Type set to A.\r\n"
        else:
            return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"