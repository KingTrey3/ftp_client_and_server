import re
import os
import shutil
import sys

def parse_ftp_input_user_command(ftp_input_data):
    """
    Parses FTP input to extract the username from the USER command (case-insensitive).
    
    Args:
        input_data (str): The raw FTP input string.
    
    Returns:
        str: Extracted username if the USER command is valid, else an error message.
    """
    # Regular expression to match the USER command (case-insensitive)
    user_command_pattern = r'^(USER)\s+([a-zA-Z0-9_.-]+)\r\n$'

    match = re.match(user_command_pattern, ftp_input_data, re.IGNORECASE)
    
    if match:
        username = match.group(2)  # Extract the username from the second capturing group
        return "331 Guest access OK, send password.\r\n"
    return "501 Syntax error in parameter.\r\n"


def parse_ftp_input_pass_command(ftp_input_data):
    pass_command_pattern = r'^(PASS)\s+([a-zA-Z0-9_.-]+)\r\n$'

    match = re.match(pass_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        password = match.group(2)
        return "230 Guest login OK.\r\n"
    return "501 Syntax error in parameter.\r\n"

def parse_ftp_input_type_code_command(ftp_input_data):
    type_code_command_pattern = r'^(?i:TYPE)\s+(A|I)\r\n$'

    match = re.match(type_code_command_pattern, ftp_input_data)

    if match:
        type_code = match.group(2)
        if match.group(2) == "I":
            return "200 Type set to I.\r\n"
        else:
            return "200 Type set to A.\r\n"

def parse_ftp_input_system_command(ftp_input_data):
    system_command_pattern = r'^(SYST)\r\n$'

    match = re.match(system_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        return "215 UNIX Type: L8.\r\n"
    return "500 Syntax error, command unrecognized.\r\n"

def parse_ftp_input_noop_command(ftp_input_data):
    noop_command_pattern = r'^(NOOP)\r\n$'

    match = re.match(noop_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        return "200 Command OK.\r\n"
    return "500 Syntax error, command unrecognized.\r\n"

def parse_ftp_input_quit_command(ftp_input_data):
    quit_command_pattern = r'^(QUIT)\r\n$'

    match = re.match(quit_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        return "200 Command OK.\r\n"
    return "500 Syntax error, command unrecognized.\r\n"

def parse_ftp_input_port_command(ftp_input_data):
    port_command_pattern = r'^(PORT)\s+((\d{1,3}),(\d{1,3}),(\d{1,3}),(\d{1,3}),(\d{1,3}),(\d{1,3}))\r\n$'

    match = re.match(port_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        numbers = list(map(int, match.group(2).split(",")))

        if all(0 <= num <= 255 for num in numbers):
            number_1 = numbers[0]
            number_2 = numbers[1]
            number_3 = numbers[2]
            number_4 = numbers[3]
            number_5 = numbers[4]
            number_6 = numbers[5]

            converted = (number_5 * 256) + number_6

            port_number = str(number_1) + "." + str(number_2) + "." + str(number_3) + "." + str(number_4) + "," + str(converted)

            return f"200 Port command successful ({port_number}).\r\n"
        return "501 Syntax error in parameter.\r\n"
    return "501 Syntax error in parameter.\r\n"

def parse_ftp_input_retr_command(ftp_input_data):
    retr_command_pattern = r'^(RETR)\s+([a-zA-Z0-9_.-]+)\r\n$'

    match = re.match(retr_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        file_name = match.group(2)

        if file_name[0] in ["/", "\\"]:
            new_file_name = file_name[1:]
        else:
            new_file_name = file_name
        retr_file_process(new_file_name)
    else:
        return "501 Syntax error in parameter.\r\n"


def retr_file_process(file_name):
    global retr_command_count

    retr_folder = "retr_files"
    if not os.path.exists(retr_folder):
        os.makedirs(retr_folder)

    if not os.path.exists(file_name):
        return "550 File not found or access denied.\r\n"
    
    sys.stdout.write("150 File status okay.\r\n")
    
    retr_command_count += 1

    new_file_name = os.path.join(retr_folder, f"file{retr_command_count}")

    shutil.copy(file_name, new_file_name)

    return "250 Requested file action completed.\r\n"

