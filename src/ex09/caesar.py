# Выводит закодированную или декодированную строку по шифру Цезаря
# python3 ./ex09/caesar.py encode 'ssh -i private.key user@school21.ru' 12
# python3 ./ex09/caesar.py decode 'eet -u bduhmfq.wqk geqd@eotaax21.dg' 12
import sys

def main():
    if len(sys.argv) != 4:
        return
        
    action = sys.argv[1]
    if action not in ['encode', 'decode']:
        raise ValueError("Wrong action")

    shift = int(sys.argv[3])
    if action == "decode":
        shift = -shift

    mod_text = []
    text = sys.argv[2]
    
    for char in text:
        if not char.isascii():
            raise ValueError("The script does not support your language yet.")
        
        if char.isalpha():
            if char.islower():
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            else:
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            mod_text.append(new_char)
        else:
            mod_text.append(char)
    
    print(''.join(mod_text))

if __name__ == '__main__':
    main()