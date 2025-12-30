import time
import os

class TimeMixRNG:
    """
    Zaman, OS entropisi ve bit karıştırma (bit mixing)
    kullanan sözde rastgele sayı üreteci.
    """

    def __init__(self):
        # Başlangıç durumu (seed)
        self.state = int.from_bytes(os.urandom(8), "big")
        self.counter = 0

    def seed(self, seed_value: int):
        if seed_value <= 0:
            raise ValueError("Seed pozitif olmalıdır")
        self.state = seed_value
        self.counter = 0

    def _mix(self, x: int) -> int:
        """
        Bit karıştırma fonksiyonu (XOR + shift + çarpma)
        """
        x ^= (x << 13) & 0xFFFFFFFFFFFFFFFF
        x ^= (x >> 7)
        x ^= (x << 17) & 0xFFFFFFFFFFFFFFFF
        x *= 0x9E3779B97F4A7C15  # golden ratio constant
        return x & 0xFFFFFFFFFFFFFFFF

    def next_rand(self, bit_length: int) -> int:
        if bit_length <= 0:
            raise ValueError("Bit uzunluğu pozitif olmalıdır")

        self.counter += 1

        # Zaman entropisi (nanosecond)
        time_entropy = time.time_ns()

        # Tüm kaynakları birleştir
        combined = self.state ^ time_entropy ^ self.counter

        # Karıştır
        mixed = self._mix(combined)

        # State güncelle
        self.state = mixed

        # İstenen bit uzunluğuna düşür
        mask = (1 << bit_length) - 1
        return mixed & mask


if __name__ == "__main__":
    rng = TimeMixRNG()

    # Zaman bazlı seed
    rng.seed(int(time.time()))

    print("32 bit rastgele sayı:", rng.next_rand(32))
    print("16 bit rastgele sayı:", rng.next_rand(16))
    print("8 bit rastgele sayı :", rng.next_rand(8))

