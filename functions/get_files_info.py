import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    ab_full_path = os.path.abspath(full_path)
    ab_working_directory = os.path.abspath(working_directory)
    if ab_working_directory != os.path.commonpath([ab_full_path, ab_working_directory]):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    try:
        dir_list = os.listdir(full_path)
        result_string = ["Result for current directory: "]
        for dir in dir_list:
            full_dir = os.path.join(full_path, dir)
            result_string.append(f"  - {dir}: file_size={os.path.getsize(full_dir)} bytes, is_dir={os.path.isdir(full_dir)}")
        final_string = "\n".join(result_string)
        return final_string
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)