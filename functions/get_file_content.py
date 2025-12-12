import os
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = (
        os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    )
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_dir):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    else:

        with open(target_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            return (
                file_content_string
                + f'[...File "{file_path}" truncated at 10000 characters]'
                if os.path.getsize(target_dir) > MAX_CHARS
                else file_content_string
            )
