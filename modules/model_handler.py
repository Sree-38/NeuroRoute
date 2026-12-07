
import ollama


def generate_response(model_name, question):

    # Disable thinking mode for Qwen3
    if model_name.startswith("qwen3"):
        question = question + " /no_think"

    response = ollama.chat(
        model=model_name,
        messages=[
            {"role": "user", "content": question}
        ]
    )

    print("\n--- MODEL PERFORMANCE ---")
    print("Generated tokens:", response.eval_count)
    print("Generation duration:", response.eval_duration / 1e9, "seconds")

    if response.eval_duration > 0:
        speed = response.eval_count / (response.eval_duration / 1e9)
        print("Generation speed:", round(speed, 2), "tokens/second")

    return response.message.content
