import re
import os
import shutil
import sys

retr_command_count = 0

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
        return False, "501 Syntax error in parameter.\r\n"


def retr_file_process(file_name):
    global retr_command_count

    retr_folder = "retr_files"
    if not os.path.exists(retr_folder):
        os.makedirs(retr_folder)

    if not os.path.exists(file_name):
        return False, "550 File not found or access denied.\r\n"
    
    sys.stdout.write("150 File status okay.\r\n")
    
    retr_command_count += 1

    new_file_name = os.path.join(retr_folder, f"file{retr_command_count}")

    shutil.copy(file_name, new_file_name)

    return True, "250 Requested file action completed.\r\n"