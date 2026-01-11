from sha_math import sha256, message_to_hash
import time
import hashlib
import matplotlib.pyplot as plt

def test_determinism():
    msg = b"test message"
    h1 = sha256(msg)
    h2 = sha256(msg)
    return h1 == h2

def test_fixed_length():
    messages = [b"a", b"abc", b"a" * 1000]
    return all(len(sha256(m)) == 64 for m in messages)

def test_avalanche_effect():
    m1 = b"hello world"
    m2 = b"hello worle"

    h1 = sha256(m1)
    h2 = sha256(m2)

    diff = sum(c1 != c2 for c1, c2 in zip(h1, h2))
    return diff >= 30

def test_collision_resistance(samples=1000):
    hashes = set()

    for i in range(samples):
        msg = f"msg{i}".encode()
        h = sha256(msg)

        if h in hashes:
            return False  # kolizja
        hashes.add(h)

    return True

def run_tests_hashing():
    print("\n=== HASHING TESTS ===\n")
    results = {
        "Determinism": test_determinism(),
        "Fixed length": test_fixed_length(),
        "Avalanche effect": test_avalanche_effect(),
        "Collision resistance": test_collision_resistance(),
    }
    for test, passed in results.items():
        print(f"{test}: {'PASSED' if passed else 'FAILED'}")
    return results

def flip_one_bit(data: bytes, byte_index=0, bit_index=0) -> bytes:
    byte_list = bytearray(data)
    byte_list[byte_index] ^= (1 << bit_index)
    return bytes(byte_list)

def bitflip_test():
    print("\n=== BITFLIP TEST ===\n")
    with open("../resources/message.txt", "rb") as f:
        data = f.read()
    modified_data = flip_one_bit(data, byte_index=0, bit_index=0)
    with open("../resources/hashed_normal.txt", "wb") as f:
        f.write(modified_data)
    message_to_hash("../resources/message.txt", "../resources/hashed_normal.txt")
    message_to_hash("../resources/message.txt", "../resources/hashed_bitflipped.txt")
    with open("../resources/hashed_normal.txt") as f:
        h1 = f.read().strip()
    with open("../resources/hashed_bitflipped.txt") as f:
        h2 = f.read().strip()
    diff = sum(c1 != c2 for c1, c2 in zip(h1, h2))
    percentage = diff / len(h1) * 100
    print(f"Różne znaki hex: {diff} / {len(h1)}")
    print(f"Zmiana: {percentage:.2f}%")
    return percentage >= 45

def hamming_distance_hex(h1: str, h2: str) -> int:
    b1 = bin(int(h1, 16))[2:].zfill(256)
    b2 = bin(int(h2, 16))[2:].zfill(256)
    return sum(bit1 != bit2 for bit1, bit2 in zip(b1, b2))

def hamming_test():
    print("\n=== HAMMING TEST ===\n")
    h1 = sha256(b"hello world")
    h2 = sha256(b"hello worle")
    distance = hamming_distance_hex(h1, h2)
    print(distance)

def test_correctness():
    print("\n=== CORRECTNESS TEST ===\n")

    messages = [
        b"",
        b"a",
        b"a" * 1000,
        b"a" * 10000,
        b"a" * 100000,
        b"a" * 1000000
    ]

    for msg in messages:
        custom_hash = sha256(msg)
        lib_hash = hashlib.sha256(msg).hexdigest()

        print(f"Message length: {len(msg)}")
        print("Our implementation  :", custom_hash)
        print("hashlib :", lib_hash)
        print("Match   :", custom_hash == lib_hash)
        print()

    return all(
        sha256(m) == hashlib.sha256(m).hexdigest()
        for m in messages
    )

def test_performance():
    print("\n=== PERFORMANCE TEST ===\n")

    messages = [
        b"a",
        b"a" * 1000,
        b"a" * 10000,
        b"a" * 100000,
        b"a" * 1000000
    ]

    sizes = []
    custom_times = []
    lib_times = []

    for msg in messages:
        size = len(msg)
        sizes.append(size)

        start = time.perf_counter()
        sha256(msg)
        custom_time = time.perf_counter() - start
        custom_times.append(custom_time)

        start = time.perf_counter()
        hashlib.sha256(msg).hexdigest()
        lib_time = time.perf_counter() - start
        lib_times.append(lib_time)

        print(f"Message length: {size}")
        print(f"Our implementation time : {custom_time:.6f} s")
        print(f"hashlib time            : {lib_time:.6f} s\n")
    plt.figure()
    plt.plot(sizes, custom_times, label="custom SHA-256")
    plt.plot(sizes, lib_times, label="hashlib SHA-256")
    plt.xlabel("Message length (bytes)")
    plt.ylabel("Time (seconds)")
    plt.title("SHA-256 performance comparison")
    plt.legend()
    plt.tight_layout()

    plt.savefig("performance_comparison.png")
    plt.close()

    print("Wykres zapisany do pliku performance_comparison.png")
