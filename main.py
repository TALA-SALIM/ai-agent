import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "prompt",
        help="The prompt to send to the AI"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output"
    )

    args = parser.parse_args()


    client = OpenAI(
        api_key=os.environ.get("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
    )


    messages = [
        {
            "role": "system",
            "content": system_prompt,
        },
        {
            "role": "user",
            "content": args.prompt,
        },
    ]


    for _ in range(20):

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0,
        )


        message = response.choices[0].message


        # إضافة رد الـ assistant للمحادثة
        messages.append(
            message
        )


        # إذا لا يوجد tool calls فالـ LLM أنهى المهمة
        if not message.tool_calls:

            print("Final response:")
            print(message.content)

            break


        # تنفيذ كل الأدوات التي طلبها الـ LLM
        for tool_call in message.tool_calls:

            result_message = call_function(
                tool_call,
                verbose=args.verbose,
            )


            if not result_message["content"]:
                raise Exception(
                    "Function returned no content"
                )


            # إضافة نتيجة الأداة للمحادثة
            messages.append(
                result_message
            )


    else:

        print(
            "Agent stopped after maximum iterations"
        )


    if args.verbose and response.usage:

        print(
            f"Prompt tokens: {response.usage.prompt_tokens}"
        )

        print(
            f"Response tokens: {response.usage.completion_tokens}"
        )


if __name__ == "__main__":
    main()