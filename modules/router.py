
import time

from modules.complexity import calculate_complexity
from modules.model_handler import generate_response
from modules.verification import verify_response
from modules.logger import log_request


def select_model(question):

    complexity, score = calculate_complexity(question)

    if complexity == "low":
        model_name = "gemma3:1b"
        fallback_model = "qwen3:1.7b"

    else:
        model_name = "qwen3:1.7b"
        fallback_model = "gemma3:1b"

    return model_name, fallback_model, complexity, score


def process_question(question):

    start_time = time.time()

    model, fallback_model, complexity, score = select_model(question)

    actual_model = model
    fallback_used = False
    verification_status = "Failed"

    print("\nComplexity:", complexity)
    print("Score:", score)
    print("Selected model:", model)

    # Attempt 1: Primary model
    try:

        answer = generate_response(model, question)

        is_valid, message = verify_response(answer)

        print("\nVerification:", message)

        if is_valid:
            verification_status = "Passed"
            print("Status: Primary model successful")

        else:
            print("Primary model response rejected.")
            raise ValueError(message)

    except Exception as error:

        print("\nPrimary model error:", error)

        # Attempt 2: Fallback model
        print("\nTrying fallback model:", fallback_model)

        fallback_used = True
        actual_model = fallback_model

        try:

            answer = generate_response(fallback_model, question)

            is_valid, message = verify_response(answer)

            print("Fallback verification:", message)

            if is_valid:
                verification_status = "Passed"
                print("Status: Fallback model successful")

            else:
                print("Fallback response rejected.")
                raise ValueError(message)

        except Exception as fallback_error:

            print("Fallback model error:", fallback_error)

            answer = (
                "NeuroRoute could not generate a valid response. "
                "Both models failed."
            )

    # Calculate total processing time
    response_time = time.time() - start_time

    # Save performance information
    log_request(
        question,
        complexity,
        score,
        model,
        actual_model,
        fallback_used,
        response_time,
        verification_status
    )

    print("\nResponse time:", round(response_time, 2), "seconds")

    return answer


# Test NeuroRoute
if __name__ == "__main__":

    question = input("Enter your question: ")

    answer = process_question(question)

    print("\nNeuroRoute Answer:")
    print(answer)
