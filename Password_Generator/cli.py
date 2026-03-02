from Password_Generator.generator import PasswordGenerator
from Password_Generator.entropy import calculate_entropy, strength_label


def run_cli():

    print("\n Secure Password Generator\n")

    length = int(input("Enter password length (default 12): ") or 12)

    use_upper = input("Include uppercase? (y/n): ").lower() == "y"
    use_lower = input("Include lowercase? (y/n): ").lower() == "y"
    use_digits = input("Include digits? (y/n): ").lower() == "y"
    use_symbols = input("Include symbols? (y/n): ").lower() == "y"

    generator = PasswordGenerator(
        length=length,
        use_upper=use_upper,
        use_lower=use_lower,
        use_digits=use_digits,
        use_symbols=use_symbols
    )

    password = generator.generate()

    pool_size = len(generator.character_pool)
    entropy = calculate_entropy(password, pool_size)
    strength = strength_label(entropy)

    print("\nGenerated Password:", password)
    print("Entropy:", entropy, "bits")
    print("Strength:", strength)