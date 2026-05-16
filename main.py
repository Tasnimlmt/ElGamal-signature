import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import random
import hashlib
import sympy
import time

class ElGamalSignatureSuite:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 ELGAMAL DIGITAL SIGNATURE SUITE 🔐")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0a0e1a')
        
        # Colors
        self.bg_color = "#0a0e1a"
        self.dlp_blue = "#0088ff"
        self.signature_cyan = "#00ccff"
        self.verification_green = "#00ff88"
        self.warning_red = "#ff4444"
        
        # ElGamal parameters
        self.p = None
        self.g = None
        self.x = None
        self.y = None
        self.current_signature = None
        self.current_message = None
        
        self.setup_ui()
        
    def setup_ui(self):
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(main_container, text="ELGAMAL DIGITAL SIGNATURE SCHEME", 
                               font=('Courier', 16, 'bold'), fg=self.dlp_blue, bg=self.bg_color)
        title_label.pack(pady=10)
        
        subtitle_label = tk.Label(main_container, text="Based on Discrete Logarithm Problem (DLP)", 
                                  font=('Courier', 10), fg=self.signature_cyan, bg=self.bg_color)
        subtitle_label.pack(pady=5)
        
        # Main frame
        main_frame = tk.Frame(main_container, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left panel - Key generation
        left_panel = tk.Frame(main_frame, bg=self.bg_color)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Key generation frame
        key_frame = tk.LabelFrame(left_panel, text="🔑 KEY GENERATION", 
                                  font=('Courier', 10, 'bold'),
                                  fg=self.dlp_blue, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        key_frame.pack(fill=tk.X, pady=10)
        
        key_control = tk.Frame(key_frame, bg=self.bg_color)
        key_control.pack(pady=10)
        
        tk.Label(key_control, text="Prime Size:", font=('Courier', 10),
                fg=self.dlp_blue, bg=self.bg_color).pack(side=tk.LEFT, padx=5)
        
        self.key_bits = ttk.Combobox(key_control, values=["512", "1024", "2048"], width=8)
        self.key_bits.set("512")
        self.key_bits.pack(side=tk.LEFT, padx=5)
        
        tk.Button(key_control, text="GENERATE KEYS", command=self.generate_keys,
                 font=('Courier', 10, 'bold'), bg=self.dlp_blue, fg='white', padx=15).pack(side=tk.LEFT, padx=10)
        
        # Public key display
        pub_frame = tk.LabelFrame(left_panel, text="🔓 PUBLIC KEY (p, g, y)", 
                                  font=('Courier', 9, 'bold'),
                                  fg=self.signature_cyan, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        pub_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.pub_key_text = tk.Text(pub_frame, height=8, font=('Courier', 8),
                                    bg='#0a1430', fg='#00ff00', wrap=tk.WORD)
        self.pub_key_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Private key display
        priv_frame = tk.LabelFrame(left_panel, text="🔒 PRIVATE KEY (x)", 
                                   font=('Courier', 9, 'bold'),
                                   fg=self.warning_red, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        priv_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.priv_key_text = tk.Text(priv_frame, height=4, font=('Courier', 8),
                                     bg='#0a1430', fg='#00ff00', wrap=tk.WORD)
        self.priv_key_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Right panel - Message and signature
        right_panel = tk.Frame(main_frame, bg=self.bg_color)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Message input
        msg_frame = tk.LabelFrame(right_panel, text="📝 MESSAGE TO SIGN", 
                                  font=('Courier', 10, 'bold'),
                                  fg=self.dlp_blue, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        msg_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.message_input = tk.Text(msg_frame, height=4, font=('Courier', 10),
                                     bg='#0a1430', fg='#00ff00', wrap=tk.WORD)
        self.message_input.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.message_input.insert('1.0', "This message is signed with ElGamal digital signature.")
        
        # Buttons
        btn_frame = tk.Frame(right_panel, bg=self.bg_color)
        btn_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(btn_frame, text="🔐 SIGN MESSAGE", command=self.sign_message,
                 font=('Courier', 10, 'bold'), bg=self.dlp_blue, fg='white', padx=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="✅ VERIFY SIGNATURE", command=self.verify_signature,
                 font=('Courier', 10, 'bold'), bg=self.verification_green, fg='black', padx=15).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="⚠️ FIXED k (VULNERABLE)", command=self.sign_fixed_k,
                 font=('Courier', 10, 'bold'), bg=self.warning_red, fg='white', padx=15).pack(side=tk.LEFT, padx=5)
        
        # Signature display
        sig_frame = tk.LabelFrame(right_panel, text="🔏 SIGNATURE (r, s)", 
                                  font=('Courier', 10, 'bold'),
                                  fg=self.signature_cyan, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        sig_frame.pack(fill=tk.X, pady=10)
        
        self.signature_text = tk.Text(sig_frame, height=5, font=('Courier', 9),
                                      bg='#0a1430', fg='#ffcc00', wrap=tk.WORD)
        self.signature_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Result display
        result_frame = tk.LabelFrame(right_panel, text="⚖️ VERIFICATION RESULT", 
                                     font=('Courier', 10, 'bold'),
                                     fg=self.verification_green, bg=self.bg_color, relief=tk.GROOVE, bd=2)
        result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.result_text = tk.Text(result_frame, height=6, font=('Courier', 10),
                                   bg='#0a1430', fg='#00ff00', wrap=tk.WORD)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Status bar
        status_frame = tk.Frame(main_container, bg='#0a1430', height=30)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = tk.Label(status_frame, text="READY | Generate keys first",
                                     font=('Courier', 9), fg=self.dlp_blue, bg='#0a1430')
        self.status_label.pack(side=tk.LEFT, padx=10)
    
    # ==================== ELGAMAL CORE FUNCTIONS ====================
    def generate_prime(self, bits=512):
        """Generate a prime number"""
        return sympy.randprime(2**(bits-1), 2**bits)
    
    def find_primitive_root(self, p):
        """Find a primitive root modulo p"""
        if p == 2:
            return 1
        
        factors = sympy.factorint(p-1)
        
        for g in range(2, min(p, 50)):
            valid = True
            for factor in factors.keys():
                if pow(g, (p-1)//factor, p) == 1:
                    valid = False
                    break
            if valid:
                return g
        return 2
    
    def generate_keys(self):
        try:
            bits = int(self.key_bits.get())
            
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', f"Generating {bits}-bit prime...\n")
            self.root.update()
            
            start_time = time.time()
            
            self.p = self.generate_prime(bits)
            self.g = self.find_primitive_root(self.p)
            self.x = random.randint(2, self.p-2)
            self.y = pow(self.g, self.x, self.p)
            
            gen_time = time.time() - start_time
            
            self.pub_key_text.delete('1.0', tk.END)
            self.pub_key_text.insert('1.0', f"p = {self.p}\n\n")
            self.pub_key_text.insert(tk.END, f"g = {self.g}\n\n")
            self.pub_key_text.insert(tk.END, f"y = g^x mod p = {self.y}\n")
            self.pub_key_text.insert(tk.END, f"\nKey size: {self.p.bit_length()} bits")
            
            self.priv_key_text.delete('1.0', tk.END)
            self.priv_key_text.insert('1.0', f"x = {self.x}\n\n")
            self.priv_key_text.insert(tk.END, "⚠️ KEEP THIS PRIVATE!")
            
            self.result_text.insert(tk.END, f"✅ Keys generated in {gen_time:.2f}s\n")
            self.result_text.insert(tk.END, f"Prime size: {self.p.bit_length()} bits\n")
            
            self.status_label.config(text=f"✅ Keys generated | {bits}-bit DLP security")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def hash_message(self, message):
        """Hash message to integer"""
        if isinstance(message, str):
            message = message.encode('utf-8')
        return int(hashlib.sha256(message).hexdigest(), 16) % self.p
    
    def sign_message(self, k=None):
        if self.p is None:
            messagebox.showerror("Error", "Generate keys first!")
            return
        
        try:
            message = self.message_input.get('1.0', tk.END).strip()
            self.current_message = message
            h = self.hash_message(message)
            
            # Generate random k
            while True:
                if k is None:
                    k = random.randint(2, self.p-2)
                if sympy.gcd(k, self.p-1) == 1:
                    break
            
            r = pow(self.g, k, self.p)
            k_inv = pow(k, -1, self.p-1)
            s = ((h - self.x * r) * k_inv) % (self.p-1)
            
            if s == 0:
                return self.sign_message()
            
            self.current_signature = (r, s)
            
            self.signature_text.delete('1.0', tk.END)
            self.signature_text.insert('1.0', f"ELGAMAL SIGNATURE\n")
            self.signature_text.insert(tk.END, f"r = {r}\n")
            self.signature_text.insert(tk.END, f"s = {s}\n")
            self.signature_text.insert(tk.END, f"\nrandom k = {k} (keep secret!)")
            
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', f"✅ Signature created!\n")
            
            self.status_label.config(text="🔐 Signature created | Randomized with ephemeral k")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def sign_fixed_k(self):
        """Demonstrate vulnerability - using fixed k"""
        if self.p is None:
            messagebox.showerror("Error", "Generate keys first!")
            return
        
        try:
            message = self.message_input.get('1.0', tk.END).strip()
            h = self.hash_message(message)
            
            # Using FIXED k (VULNERABLE!)
            fixed_k = 12345
            
            if sympy.gcd(fixed_k, self.p-1) != 1:
                messagebox.showerror("Error", "Fixed k not invertible! Try different keys.")
                return
            
            r = pow(self.g, fixed_k, self.p)
            k_inv = pow(fixed_k, -1, self.p-1)
            s = ((h - self.x * r) * k_inv) % (self.p-1)
            
            self.signature_text.delete('1.0', tk.END)
            self.signature_text.insert('1.0', f"⚠️ VULNERABLE SIGNATURE (fixed k)\n")
            self.signature_text.insert(tk.END, f"r = {r}\n")
            self.signature_text.insert(tk.END, f"s = {s}\n")
            self.signature_text.insert(tk.END, f"\nFIXED k = {fixed_k} (REUSED!)\n")
            self.signature_text.insert(tk.END, "⚠️ This is INSECURE - private key can be recovered!")
            
            self.result_text.delete('1.0', tk.END)
            self.result_text.insert('1.0', "⚠️ VULNERABLE SIGNATURE!\n")
            self.result_text.insert(tk.END, "Using same k for different signatures reveals private key.\n")
            self.result_text.insert(tk.END, "This is how the PlayStation 3 signing key was compromised.\n")
            
            self.status_label.config(text="⚠️ Fixed k demonstration | NEVER reuse k!")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def verify_signature(self):
        if self.p is None:
            messagebox.showerror("Error", "Generate keys first!")
            return
        
        if self.current_signature is None:
            messagebox.showerror("Error", "Sign a message first!")
            return
        
        try:
            message = self.message_input.get('1.0', tk.END).strip()
            r, s = self.current_signature
            
            h = self.hash_message(message)
            
            # Check bounds
            if not (0 < r < self.p and 0 < s < self.p-1):
                self.result_text.insert(tk.END, "\n❌ Invalid signature parameters!\n")
                return
            
            # Verify: g^h ≡ y^r * r^s (mod p)
            left = pow(self.g, h, self.p)
            right = (pow(self.y, r, self.p) * pow(r, s, self.p)) % self.p
            
            self.result_text.insert(tk.END, "\n" + "=" * 50 + "\n")
            self.result_text.insert(tk.END, "VERIFICATION RESULT\n")
            self.result_text.insert(tk.END, "-" * 50 + "\n")
            
            if left == right:
                self.result_text.insert(tk.END, "✅ SIGNATURE IS VALID!\n\n")
                self.result_text.insert(tk.END, "Mathematical proof:\n")
                self.result_text.insert(tk.END, f"  g^h mod p = {left}\n")
                self.result_text.insert(tk.END, f"  y^r·r^s mod p = {right}\n")
                self.result_text.insert(tk.END, "  → Identity confirmed!\n\n")
                self.result_text.insert(tk.END, "Guarantees:\n")
                self.result_text.insert(tk.END, "  ✓ Authenticity - Signed by private key holder\n")
                self.result_text.insert(tk.END, "  ✓ Integrity - Message unchanged\n")
                self.result_text.insert(tk.END, "  ✓ Non-repudiation - Signer cannot deny\n")
                self.status_label.config(text="✅ Signature valid | Authenticity confirmed")
            else:
                self.result_text.insert(tk.END, "❌ SIGNATURE IS INVALID!\n\n")
                self.result_text.insert(tk.END, f"Left:  g^h = {left}\n")
                self.result_text.insert(tk.END, f"Right: y^r·r^s = {right}\n\n")
                self.result_text.insert(tk.END, "Possible reasons:\n")
                self.result_text.insert(tk.END, "  • Message has been tampered with\n")
                self.result_text.insert(tk.END, "  • Wrong public key\n")
                self.result_text.insert(tk.END, "  • Signature corrupted\n")
                self.status_label.config(text="❌ Signature invalid | Message may be tampered")
        except Exception as e:
            messagebox.showerror("Error", str(e))

def main():
    root = tk.Tk()
    app = ElGamalSignatureSuite(root)
    root.mainloop()

if __name__ == "__main__":
    print("Starting ElGamal Signature Suite...")
    print("GUI window should open shortly.")
    main()