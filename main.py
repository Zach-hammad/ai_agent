import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import call_function


def main():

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

    schema_get_file_content = types.FunctionDeclaration(
        name="get_file_content",
        description="Get specfic file content from the working directory",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="The file path from which we want to display said files contents.",
                ),
            },
        ),
    )

    schema_run_python_file = types.FunctionDeclaration(
        name="run_python_file",
        description="Runs an executable python file with args from current working directory",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="The file path of the python file we want to run within current working directory",
                ),
                "args": types.Schema(
                    type=types.Type.ARRAY,
                    description="list of arguments to be ran with python file",
                    items=types.Schema(
                        type=types.Type.STRING,
                        description="Items within the array of arguments",
                    ),
                ),
            },
        ),
    )

    schema_write_file = types.FunctionDeclaration(
        name="write_file",
        description="Writes to a file with specified contents in current working directory",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="The file path of file we writing over.",
                ),
                "content": types.Schema(
                    type=types.Type.STRING,
                    description="The content we writing over the file with.",
                ),
            },
        ),
    )
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ],
    )
    load_dotenv()
    api_key = (
        os.environ.get("GEMINI_API_KEY")
        if os.environ.get("GEMINI_API_KEY")
        else RuntimeError("API key not found")
    )
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    iter = 0
    max_iter = 20
    while iter < max_iter:
        iter += 1
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
        messages.append(response.candidates[0].content)
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(
                f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}"
            )
        lst = []
        if response.function_calls:
            for i in response.function_calls:
                res = call_function(i, args.verbose)
                if res.parts[0].function_response.response:
                    lst.append(res.parts[0])
                    if args.verbose:
                        print(f"-> {res.parts[0].function_response.response}")
                else:
                    raise Exception("Function call response missing required data")
            lst = types.Content(role="user", parts=lst)
            messages.append(lst)
        elif response.text:
            print(response.text)
            break
        else:
            print("No function calls made")
            break


if __name__ == "__main__":
    main()
