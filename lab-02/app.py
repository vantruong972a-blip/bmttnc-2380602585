from flask import Flask, render_template, request, json
from cipher.caesar import CaesarCipher
# Nhập (Import) các lớp xử lý thuật toán tương ứng từ thư mục cipher của bạn
# Đảm bảo bạn đã định nghĩa các class này bên trong thư mục cipher nhé
from cipher.vigenere.vigenere_cipher import VigenereCipher
from cipher.playfair import PlayfairCipher
from cipher.railfence import RailFenceCipher

app = Flask(__name__)

# ==========================================
# ROUTER ROUTES FOR HOME PAGE
# ==========================================
@app.route("/")
def home():
    return render_template('index.html')


# ==========================================
# CAESAR CIPHER
# ==========================================
@app.route("/caesar")
def caesar():
    return render_template('caesar.html')

@app.route("/encrypt", methods=['POST'])
def caesar_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    Caesar = CaesarCipher()
    encrypted_text = Caesar.encrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"

@app.route("/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    Caesar = CaesarCipher()
    decrypted_text = Caesar.decrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"


# ==========================================
# VIGENÈRE CIPHER
# ==========================================
@app.route("/vigenere")
def vigenere():
    return render_template('vigenere.html')

@app.route("/vigenere/encrypt", methods=['POST'])
def vigenere_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKeyPlain']
    
    try:
        vigenere_obj = VigenereCipher()
        # SỬA TẠI ĐÂY: Đổi từ encrypt_text sang encrypt
        encrypted_text = vigenere_obj.encrypt(text, key)  
        
        return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"
    except ValueError as e:
        return f"<div style='color: red; font-size: 18px;'><b>Lỗi:</b> {str(e)}</div><br/><a href='/vigenere'>Quay lại</a>"

@app.route("/vigenere/decrypt", methods=['POST'])
def vigenere_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKeyCipher']
    
    try:
        vigenere_obj = VigenereCipher()
        # SỬA TẠI ĐÂY: Đổi từ decrypt_text sang decrypt
        decrypted_text = vigenere_obj.decrypt(text, key)  
        
        return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"
    except ValueError as e:
        return f"<div style='color: red; font-size: 18px;'><b>Lỗi:</b> {str(e)}</div><br/><a href='/vigenere'>Quay lại</a>"


# ==========================================
# PLAYFAIR CIPHER
# ==========================================
@app.route("/playfair")
def playfair():
    return render_template('playfair.html')

@app.route("/playfair/encrypt", methods=['POST'])
def playfair_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKeyPlain']  # Khóa dạng chuỗi (String)
    try:
        playfair_obj = PlayfairCipher()
        encrypted_text = playfair_obj.encrypt_text(text, key)  # Đổi tên hàm cho đúng với class của bạn
        return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"
    except ValueError as e:
        return f"<div style='color: red; font-size: 18px;'><b>Lỗi:</b> {str(e)}</div><br/><a href='/playfair'>Quay lại</a>"

@app.route("/playfair/decrypt", methods=['POST'])
def playfair_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKeyCipher']  # Khóa dạng chuỗi (String)
    try:
        playfair_obj = PlayfairCipher()
        decrypted_text = playfair_obj.decrypt_text(text, key)  # Đổi tên hàm cho đúng với class của bạn
        return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"
    except ValueError as e:
        return f"<div style='color: red; font-size: 18px;'><b>Lỗi:</b> {str(e)}</div><br/><a href='/playfair'>Quay lại</a>"


# ==========================================
# RAIL FENCE CIPHER
# ==========================================
@app.route("/railfence")
def railfence():
    return render_template('railfence.html')

@app.route("/railfence/encrypt", methods=['POST'])
def railfence_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])  # Khóa dạng số nguyên (Integer)
    railfence_obj = RailFenceCipher()
    encrypted_text = railfence_obj.encrypt_text(text, key)  # Đổi tên hàm cho đúng với class của bạn
    return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"

@app.route("/railfence/decrypt", methods=['POST'])
def railfence_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])  # Khóa dạng số nguyên (Integer)
    railfence_obj = RailFenceCipher()
    decrypted_text = railfence_obj.decrypt_text(text, key)  # Đổi tên hàm cho đúng với class của bạn
    return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"


# ==========================================
# MAIN FUNCTION
# ==========================================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)  