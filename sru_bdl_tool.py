# Sonic Rumble .bdl Tool
# Written by Somwonere
# Original C# decryption code by Modder4869 https://github.com/Modder4869/StudioDev/commit/72c69deacaeb8c63800feb95ef5f9e3ea179f65c

import sys
import os.path

key = bytearray.fromhex("F75688A3F53088B472AC09")

def usage():
    print("Usage: python " + sys.argv[0] + " 0123456789abcdef0123456789abcd.(bdl|bundle)")
    sys.exit(1)

if len(sys.argv) == 2:
    if os.path.exists(sys.argv[1]):
        with open(sys.argv[1], "rb") as f:
            data = list(f.read())
        print("Data size:", len(data))
        count = min(len(data), 256)
        keyIndex = len(data) % len(key)
        print("keyIndex", keyIndex)
        
        if sys.argv[1][-4:] == ".bdl": #Decryption
            for i in range(count):
                print("Byte " + str(i) + " decryption:"," Number:",data[i]," Key:",key[keyIndex % len(key)]," Result:",data[i] ^ key[keyIndex % len(key)])
                data[i] ^= key[keyIndex % len(key)]
                keyIndex += 1
            with open(str(sys.argv[1][:30] + "_decrypt.bundle"), "wb") as f:
                f.write(bytearray(data))
        
        elif sys.argv[1][-7:] == ".bundle": #Encryption
            for i in range(count):
                for byte in range(257): # 00 to FF byte check, set to 257 for checking if it's not valid
                    if byte == data[i] ^ key[keyIndex % len(key)]:
                        print("Byte " + str(i) + " encryption:"," Number:",byte," Key:",key[keyIndex % len(key)]," Result:",data[i] ^ key[keyIndex % len(key)])
                        data[i] = byte
                        break
                    elif byte == 256:
                        print("Number goes over 0xFF, byte can't be encrypted")
                        sys.exit(1)
                keyIndex += 1
            with open(str(sys.argv[1][:30] + "_encrypt.bdl"), "wb") as f:
                f.write(bytearray(data))
        else:
            print("The input should be encrypted .bdl or decrypted .bundle")
            usage()
        print("Please note that the game only decrypts/encrypts the first 256 bytes to make it a valid AssetBundle. Enjoy!")
    else:
        print("File " + sys.argv[1] + " does not exist")
        usage()
else: usage()
