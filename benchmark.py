
import ollama
import time
import os

models = ["gemma3:1b", "qwen3:1.7b"]

questions = {
    "Low": "What is Python?",

    "Medium": "Explain supervised learning and give an example of how it is used.",

    "High": "Compare decision trees and random forests, analyse their limitations, and recommend the better algorithm for a large dataset."
}

results = []

# Start a fresh answer file for every benchmark run
with open("benchmark_answers.txt", "w", encoding="utf-8") as file:
    file.write("NEUROROUTE MODEL QUALITY BENCHMARK\n")


for model in models:

    print("\n================================")
    print("Testing model:", model)
    print("================================")

    for level, question in questions.items():

        print(f"\nTesting {level} complexity...")

        prompt = question

        if model.startswith("qwen3"):
            prompt += " /no_think"

        start_time = time.time()

        response = ollama.chat(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        total_time = time.time() - start_time

        answer = response.message.content

        tokens = response.eval_count
        generation_time = response.eval_duration / 1e9

        speed = tokens / generation_time if generation_time > 0 else 0

        # Save every answer
        with open("benchmark_answers.txt", "a", encoding="utf-8") as file:
            file.write(f"\n\n{'='*60}\n")
            file.write(f"Model: {model}\n")
            file.write(f"Complexity: {level}\n")
            file.write(f"Question: {question}\n")
            file.write(f"Answer:\n{answer}\n")

        # Save performance metrics
        results.append({
            "Model": model,
            "Complexity": level,
            "Tokens": tokens,
            "Generation Time": round(generation_time, 2),
            "Tokens/Second": round(speed, 2),
            "Total Time": round(total_time, 2)
        })

        print("Generated tokens:", tokens)
        print("Generation time:", round(generation_time, 2), "seconds")
        print("Speed:", round(speed, 2), "tokens/second")
        print("Total time:", round(total_time, 2), "seconds")


print("\n\n========== FINAL BENCHMARK RESULTS ==========")

for result in results:
    print(result)

# Save performance results as CSV
import pandas as pd

df = pd.DataFrame(results)
df.to_csv("benchmark_results.csv", index=False)

print("\nBenchmark results saved to benchmark_results.csv")
print("All six answers saved to benchmark_answers.txt")
