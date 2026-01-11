from sha_tests import run_tests_hashing, bitflip_test, hamming_test, test_performance, test_correctness
from src.sha_math import message_to_hash

if __name__ == "__main__":
    run_tests_hashing()
    bitflip_test()
    print("\n=== HASHING MR TADEUSZ ===\n")
    print(message_to_hash("../resources/pan_tadeusz.txt", "../resources/pan_tadeusz_hash.txt"))
    hamming_test()
    test_correctness()
    test_performance()
