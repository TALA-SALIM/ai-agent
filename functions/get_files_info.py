import os


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files and directories in a specified directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "The directory to list files from, relative to the working directory.",
                },
            },
            "required": [],
        },
    },
}


def get_files_info(working_directory, directory="."):

    target_dir = os.path.join(
        working_directory,
        directory
    )

    if not os.path.isdir(target_dir):
        return f"Error: {directory} is not a directory"

    result = f"Contents of {directory}:\n"

    for item in os.listdir(target_dir):

        item_path = os.path.join(
            target_dir,
            item
        )

        file_size = os.path.getsize(item_path)
        is_dir = os.path.isdir(item_path)

        result += (
            f"- {item}: "
            f"file_size={file_size} bytes, "
            f"is_dir={is_dir}\n"
        )

    return result