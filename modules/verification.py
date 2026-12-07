
def verify_response(response):

    # Check whether a response was generated
    if response is None:
        return False, "Response is None"

    # Check whether the response is text
    if not isinstance(response, str):
        return False, "Response is not text"

    # Remove unnecessary spaces
    response = response.strip()

    # Check whether the response is empty
    if not response:
        return False, "Empty response"

    return True, "Response is valid"


# Test verification
if __name__ == "__main__":

    test_responses = [
        "Python is a programming language.",
        "",
        None,
        "Random Forest combines multiple decision trees."
    ]

    for response in test_responses:

        is_valid, message = verify_response(response)

        print("\nResponse:", response)
        print("Valid:", is_valid)
        print("Message:", message)
