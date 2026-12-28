import os
import subprocess
def run_python_file(working_directory, file_path, args = None):
    try:
        working_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path, file_path))
        if os.path.commonpath([working_path, target_path]) != working_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_path) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args:
            command.extend(args)
        result = subprocess.run(command, cwd=working_path, capture_output=True, text=True, timeout=30)
        returncode = ""
        outputstatus = ""
        if result.returncode != 0:
            returncode = f"Process exited with code {result.returncode}"
        if result.stdout == "" and result.stderr == "":
            outputstatus = "No output produced"
        else:
            outputstatus = f"STDOUT:{result.stdout} STDERR:{result.stderr}"
        return f"{returncode} {outputstatus}"
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "function to RUN a python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to the file",
                },
                "args": {
                    "type": "array",
                    "description": "Optional arguments to pass",
                    "items": {
                        "type": "string"
                    },
                },
            },
            "required": ["file_path"],
        },
    },
}