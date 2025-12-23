import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = (
        os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    )
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.exists(target_dir):
        return f'Error: File "{file_path}" not found.'
    elif not os.path.basename(file_path).endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    else:
        try:
            cwd = working_dir_abs
            complete = subprocess.run(
                ["python", f"{os.path.basename(file_path)}"] + args,
                cwd=cwd,
                timeout=30,
                stderr=subprocess.PIPE,
                stdout=subprocess.PIPE,
                text=True,
            )
            if complete.stderr == "" and complete.stdout == "":
                return "No output produced"
            else:
                if complete.returncode != 0:
                    return f"STDOUT: {complete.stdout}\nSTDERR: {complete.stderr}\nProcess exited with code {complete.returncode}"
                else:
                    return f"STDOUT: {complete.stdout}\nSTDERR: {complete.stderr}"
        except Exception as e:
            return f"Error: executing Python file: {e}"
