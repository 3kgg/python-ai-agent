import os

def get_files_info(working_directory, directory = "."):
    try:
        working_path = os.path.abspath(working_directory)
        if os.path.isdir(os.path.normpath(os.path.join(working_path, directory))) == False:
            return f'Error: "{directory}" is not a directory'
        target_path = os.path.normpath(os.path.join(working_path, directory))
        valid_target_dir = os.path.commonpath([working_path, target_path]) == working_path
        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    

        all_strings = []

        for item in os.listdir(target_path):
            size = os.path.getsize(os.path.join(target_path, item))
            is_dir = os.path.isdir(os.path.join(target_path, item))
            string = f"- {item}: file_size={size} bytes, is_dir={is_dir}"
            all_strings.append(string)

        return ("\n  ".join(all_strings))

    except Exception as e:
            return f"Error: {e}"

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

    