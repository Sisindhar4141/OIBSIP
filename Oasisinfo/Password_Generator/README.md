# Random Password Generator

A secure random password generator that allows customization of password components including uppercase letters, lowercase letters, numbers, and special symbols.

## Description

This Python application generates random passwords with user-specified characteristics. Users can choose to include or exclude uppercase letters, lowercase letters, numbers, and symbols, and specify the desired password length.

## Features

- Customizable password length
- Option to include uppercase letters (A-Z)
- Option to include lowercase letters (a-z)
- Option to include numbers (0-9)
- Option to include special symbols and punctuation
- Shuffled password output for enhanced randomness
- User-friendly prompts

## Requirements

- Python 3.x
- Built-in libraries: `random`, `string`, `time`

## Usage

```bash
python password_generator.py
```

The program will prompt you for:
1. **Password Length**: Enter the desired length of the password
2. **Uppercase Letters**: Enter 'Y' to include uppercase letters, 'n' to exclude
3. **Lowercase Letters**: Enter 'Y' to include lowercase letters, 'n' to exclude
4. **Numbers**: Enter 'Y' to include numbers, 'n' to exclude
5. **Symbols**: Enter 'Y' to include symbols/punctuation, 'n' to exclude

The password will be generated and displayed after a 3-second delay.

## Example

```
Enter the length of the password: 12
Enter 'Y' if you want Upper case char else 'n': Y
Enter 'Y' if you want lower case char else 'n': Y
Enter 'Y' if you want include number else 'n': Y
Enter 'Y' if you want include Symbole else 'n': Y

The length of the password is..  12

Your password is generating...
Your password is :  aB3$xYz9#Kp2
```

## Installation

No external dependencies required. Just ensure you have Python 3.x installed.

## Security Notes

- Generated passwords are random and unique each time
- The shuffling feature ensures better randomization
- For production use, consider using additional security libraries

## Author

Created as part of OIBSIP internship project

## License

Open source project
