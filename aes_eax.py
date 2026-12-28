import base64
import tkinter as tk
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def do_encrypt():
    secret_key = get_random_bytes(16)
    plain = input_entry.get().encode()

    aes = AES.new(secret_key, AES.MODE_EAX)
    encrypted, auth_tag = aes.encrypt_and_digest(plain)

    key_entry.delete(0, tk.END)
    key_entry.insert(0, base64.b64encode(secret_key).decode())

    nonce_entry.delete(0, tk.END)
    nonce_entry.insert(0, base64.b64encode(aes.nonce).decode())

    tag_entry.delete(0, tk.END)
    tag_entry.insert(0, base64.b64encode(auth_tag).decode())

    cipher_entry.delete(0, tk.END)
    cipher_entry.insert(0, base64.b64encode(encrypted).decode())

def do_decrypt(): 
    
    secret_key = base64.b64decode(key_entry.get())
    nonce = base64.b64decode(nonce_entry.get())
    auth_tag = base64.b64decode(tag_entry.get())
    encrypted = base64.b64decode(cipher_entry.get())

    aes = AES.new(secret_key, AES.MODE_EAX, nonce=nonce)
    decrypted = aes.decrypt_and_verify(encrypted, auth_tag)

    output_entry.delete(0, tk.END)
    output_entry.insert(0, decrypted.decode())

app = tk.Tk()
app.title("AES-EAX Cipher App")

tk.Label(app, text="Plaintext:").grid(row=0, column=0, padx=5, pady=5)
input_entry = tk.Entry(app, width=40)
input_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Button(app, text="Encrypt Text", command=do_encrypt).grid(row=1, column=1, pady=5)

tk.Label(app, text="Secret Key:").grid(row=2, column=0, padx=5, pady=5)
key_entry = tk.Entry(app, width=40)
key_entry.grid(row=2, column=1, padx=5, pady=5)

tk.Label(app, text="Nonce:").grid(row=3, column=0, padx=5, pady=5)
nonce_entry = tk.Entry(app, width=40)
nonce_entry.grid(row=3, column=1, padx=5, pady=5)

tk.Label(app, text="Auth Tag:").grid(row=4, column=0, padx=5, pady=5)
tag_entry = tk.Entry(app, width=40)
tag_entry.grid(row=4, column=1, padx=5, pady=5)

tk.Label(app, text="Ciphertext:").grid(row=5, column=0, padx=5, pady=5)
cipher_entry = tk.Entry(app, width=40)
cipher_entry.grid(row=5, column=1, padx=5, pady=5)

tk.Button(app, text="Decrypt Text", command=do_decrypt).grid(row=6, column=1, pady=5)

tk.Label(app, text="Decrypted:").grid(row=7, column=0, padx=5, pady=5)
output_entry = tk.Entry(app, width=40)
output_entry.grid(row=7, column=1, padx=5, pady=5)

app.mainloop()
