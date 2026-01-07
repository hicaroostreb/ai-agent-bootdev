import os
import sys
from prompts import system_prompt
from call_function import available_functions, call_function
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise Exception("GEMINI_API_KEY not found in .env file.")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output",
    )
    args = parser.parse_args()

    # Inicializa a lista de mensagens com o prompt do usuário
    messages = [args.user_prompt]

    # Loop do agente (máximo de 20 iterações)
    for iteration in range(20):
        if args.verbose:
            print(f"\n=== Iteration {iteration + 1} ===")

        # Gera resposta do modelo
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )

        if args.verbose and iteration == 0:
            print(f"User prompt: {args.user_prompt}")
            if response.usage_metadata:
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(
                    f"Response tokens: {response.usage_metadata.candidates_token_count}"
                )

        # Adiciona as respostas do modelo ao histórico de mensagens
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # Lista para armazenar os resultados das funções
        function_responses = []

        # Verificar se há chamadas de função
        if response.function_calls:
            for function_call in response.function_calls:
                # Chama a função
                function_call_result = call_function(
                    function_call, verbose=args.verbose
                )

                # Valida o resultado
                if not function_call_result.parts:
                    raise Exception("Function call result has no parts")

                if function_call_result.parts[0].function_response is None:
                    raise Exception("Function response is None")

                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Function response.response is None")

                # Adiciona à lista de resultados
                function_responses.append(function_call_result.parts[0])

                # Se verbose, imprime o resultado
                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )

            # Adiciona os resultados das funções ao histórico como mensagem do usuário
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            # Não há mais chamadas de função, então temos a resposta final
            if args.verbose:
                print("\nFinal response:")
            else:
                print("Final response:")
            print(response.text)
            return

    # Se chegou aqui, atingiu o limite de iterações sem resposta final
    print("Error: Maximum iterations reached without final response")
    sys.exit(1)


if __name__ == "__main__":
    main()
