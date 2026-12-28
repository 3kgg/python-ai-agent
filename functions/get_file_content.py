import os
import config

def get_file_content(working_directory, file_path):
    try:
        working_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path, file_path))
        valid_target_file = os.path.commonpath([working_path, target_path]) == working_path
        if valid_target_file == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_path) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_path, "r") as f:
            file_contents = f.read(config.MAX_CHARS)
            if f.read(config.MAX_CHARS + 1):
                file_contents += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'
        return file_contents
    except Exception as e:
                return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read a file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path",
                },
            },
            "required": ["file_path"],
        },
    },
}