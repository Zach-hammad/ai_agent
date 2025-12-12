import os


def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = (
        os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    )

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    else:
        lines = []
        for i in os.listdir(target_dir):
            result = os.path.join(target_dir, i)
            is_dir = os.path.isdir(result)
            size = os.path.getsize(result)
            lines.append(f"- name: {i} file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(lines)
