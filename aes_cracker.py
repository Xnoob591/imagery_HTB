#!/usr/bin/env python3
"""
Simple AES Cracker for .zip.aes files using pyAesCrypt and rockyou.txt
"""

import os
import sys
import pyAesCrypt

def crack_zip_aes(encrypted_file, wordlist_path):
    """
    Crack AES encrypted .zip.aes file using password wordlist
    """
    if not os.path.exists(encrypted_file):
        print(f"Error: Encrypted file '{encrypted_file}' not found!")
        return False
    
    if not os.path.exists(wordlist_path):
        print(f"Error: Wordlist '{wordlist_path}' not found!")
        return False
    
    # Output file name (remove .aes extension)
    output_file = encrypted_file.replace('.aes', '')
    
    print(f"[*] Starting AES decryption attack...")
    print(f"[*] Target: {encrypted_file}")
    print(f"[*] Wordlist: {wordlist_path}")
    print(f"[*] Output will be: {output_file}")
    print("-" * 50)
    
    attempts = 0
    
    try:
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as wordlist:
            for line in wordlist:
                password = line.strip()
                if not password:
                    continue
                
                attempts += 1
                if attempts % 1000 == 0:
                    print(f"[*] Attempts: {attempts}, Trying: '{password}'")
                
                try:
                    # Try to decrypt with current password
                    pyAesCrypt.decryptFile(encrypted_file, output_file, password)
                    
                    # If we reach here, decryption was successful!
                    print(f"\n[SUCCESS] Password found: '{password}'")
                    print(f"[SUCCESS] File decrypted to: {output_file}")
                    
                    # Verify the decrypted file exists and has content
                    if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
                        print(f"[SUCCESS] Decrypted file size: {os.path.getsize(output_file)} bytes")
                        return True
                    else:
                        print("[WARNING] File decrypted but appears to be empty/corrupt")
                        continue
                        
                except ValueError:
                    # Wrong password - continue to next attempt
                    continue
                
    
    except KeyboardInterrupt:
        print(f"\n[*] Interrupted by user after {attempts} attempts")
        return False
    except Exception as e:
        print(f"[ERROR] Reading wordlist: {e}")
        return False
    
    print(f"\n[FAILED] No valid password found after {attempts} attempts")
    return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python aes_cracker_simple.py <file.zip.aes> [wordlist]")
        print("Example: python aes_cracker_simple.py backup.zip.aes")
        print("Example: python aes_cracker_simple.py backup.zip.aes rockyou.txt")
        sys.exit(1)
    
    encrypted_file = sys.argv[1]
    wordlist = sys.argv[2] if len(sys.argv) > 2 else "rockyou.txt" #shorthand if
    
    if not encrypted_file.endswith('.aes'):
        print("[WARNING] File doesn't have .aes extension, but will try anyway...")
    
    success = crack_zip_aes(encrypted_file, wordlist)
    
    if success:
        print("\n🎉 Success! File decrypted.")
    else:
        print("\n❌ Failed to decrypt file.")

if __name__ == "__main__":
    main()