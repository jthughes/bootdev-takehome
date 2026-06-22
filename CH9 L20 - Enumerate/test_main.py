from main import get_leaderboard_rank

run_cases = [
    (
        ["Adolin", "Elit", "Salinor", "Resi"],
        [(1, "Adolin"), (2, "Elit"), (3, "Salinor"), (4, "Resi")],
    ),
    (
        [
            "Han Solo",
            "Greedo",
        ],
        [(1, "Han Solo"), (2, "Greedo")],
    ),
]

submit_cases = run_cases + [
    ([], None),
    (
        ["John-117", "Frederic-104", "Kelly-087", "Linda-058"],
        [(1, "John-117"), (2, "Frederic-104"), (3, "Kelly-087"), (4, "Linda-058")],
    ),
]


def test(input, expected_output):
    print("---------------------------------")
    print(f"Input list: {input}")
    print(f"Expected ranked usernames: {expected_output}")
    result = get_leaderboard_rank(input)
    print(f"Actual ranked usernames: {result}")
    if result == expected_output:
        print("Pass")
        return True
    print("Fail")
    return False


def main():
    passed = 0
    failed = 0
    skipped = len(submit_cases) - len(test_cases)
    for test_case in test_cases:
        correct = test(*test_case)
        if correct:
            passed += 1
        else:
            failed += 1
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    if skipped > 0:
        print(f"{passed} passed, {failed} failed, {skipped} skipped")
    else:
        print(f"{passed} passed, {failed} failed")


test_cases = submit_cases
if "__RUN__" in globals():
    test_cases = run_cases

main()
