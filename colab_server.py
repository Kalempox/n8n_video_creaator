import os
import sys

# Colab Kontrolü ve Kurulum
if 'google.colab' in sys.modules:
    print("⏳ Sistem güncelleniyor... (LaTeX ve Manim yükleniyor...)")
    os.system("pip install manim flask pyngrok > /dev/null 2>&1")
    os.system("apt-get install ffmpeg texlive texlive-latex-extra texlive-fonts-recommended dvipng cm-super -y > /dev/null 2>&1")
    print("✅ Yükleme tamamlandı!")

from flask import Flask, request, jsonify
from pyngrok import ngrok, conf
from google.colab import drive
import subprocess
import shutil
import glob

# --- GÜVENLİK AYARI (SECRETS) ---
# Token kodun içine yazılmaz! Colab'ın kasasından (userdata) çekilir.
NGROK_TOKEN = None

try:
    from google.colab import userdata
    NGROK_TOKEN = userdata.get('NGROK_TOKEN')
except:
    pass

# Eğer kasada yoksa, çalışırken kullanıcıdan iste (Kodun içinde saklama)
if not NGROK_TOKEN:
    print("⚠️ UYARI: Ngrok Token bulunamadı!")
    NGROK_TOKEN = input("Lütfen Ngrok Token'ınızı buraya yapıştırın ve Enter'a basın: ")

conf.get_default().auth_token = NGROK_TOKEN

# --- SUNUCU ---
app = Flask(__name__)
port = 5000

# Tüneli Başlat
ngrok.kill()
try:
    public_url = ngrok.connect(port).public_url
    print(f"\n🚀 FABRİKA HAZIR!")
    print(f"👇 Render Linki: {public_url}/video-yapy")
    print(f"👇 Birleştirme Linki: {public_url}/birlestir")
except Exception as e:
    print(f"❌ Tünel Hatası: {e}")

# --- RENDER FONKSİYONLARI ---
@app.route('/video-yapy', methods=['POST'])
def generate_video():
    try:
        content = request.json
        raw_code = content.get('code', '')
        target_filename = content.get('filename', 'sahne_yok.mp4')
        folder_name = content.get('folder_name', 'Genel_Dersler')
        
        if not target_filename.endswith(".mp4"): target_filename += ".mp4"
        print(f"📥 {folder_name} -> {target_filename} işleniyor...")

        # Temizlik
        if os.path.exists(target_filename): os.remove(target_filename)
        for root, dirs, files in os.walk("."):
            if target_filename in files:
                try: os.remove(os.path.join(root, target_filename))
                except: pass

        # Kod Hazırlama
        final_code = raw_code.replace('```python', '').replace('```', '').strip()
        # "Cımbız" yöntemiyle alınan temiz kodda header yoksa ekle
        if "from manim import *" not in final_code:
            final_code = "from manim import *; config.disable_caching = True; config.verbosity = 'ERROR';\n" + final_code

        with open("scene.py", "w") as f:
            f.write(final_code)

        # Render Komutu
        cmd = ["manim", "-qh", "--disable_caching", "-o", target_filename, "--media_dir", ".", "scene.py", "VideoScene"]
        process = subprocess.run(cmd, capture_output=True, text=True)

        # Dosya Kayıt
        found_path = None
        if os.path.exists(target_filename):
            found_path = os.path.abspath(target_filename)
        else:
            for root, dirs, files in os.walk("."):
                if target_filename in files:
                    found_path = os.path.abspath(os.path.join(root, target_filename))
                    break
        
        if found_path:
            # Drive
            if not os.path.exists('/content/drive'): drive.mount('/content/drive')
            drive_base = "/content/drive/My Drive"
            target_folder = os.path.join(drive_base, folder_name)
            if not os.path.exists(target_folder): os.makedirs(target_folder)
            shutil.copy(found_path, os.path.join(target_folder, target_filename))
            
            # Merge Havuzu
            merge_base = "READY_TO_MERGE"
            if not os.path.exists(merge_base): os.makedirs(merge_base)
            merge_dest = os.path.abspath(os.path.join(merge_base, target_filename))
            if found_path != merge_dest:
                if os.path.exists(merge_dest): os.remove(merge_dest)
                shutil.copy(found_path, merge_dest)

            print(f"✅ Başarılı: {target_filename}")
            return jsonify({"status": "success", "file": target_filename}), 200
        else:
            print(f"❌ HATA: Video oluşmadı.")
            # Hata loglarını konsola bas ki görelim
            print("--- MANIM LOG ---")
            print(process.stderr)
            print("-----------------")
            return jsonify({"status": "error", "message": "Video oluşmadı", "logs": process.stderr}), 500

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# --- BİRLEŞTİRME FONKSİYONU ---
@app.route('/birlestir', methods=['POST'])
def merge_videos():
    try:
        content = request.json
        folder_name = content.get('folder_name', 'Genel_Dersler')
        print("🎬 BİRLEŞTİRME BAŞLIYOR...")
        
        video_files = sorted(glob.glob("READY_TO_MERGE/sahne_*.mp4"))
        if not video_files: return jsonify({"status": "error", "message": "Video yok!"}), 400

        with open("file_list.txt", "w") as f:
            for file in video_files:
                f.write(f"file '{os.path.abspath(file)}'\n")
        
        output_name = f"Ders_Tamami.mp4"
        if os.path.exists(output_name): os.remove(output_name)
        
        cmd = ["ffmpeg", "-f", "concat", "-safe", "0", "-i", "file_list.txt", "-c", "copy", output_name]
        subprocess.run(cmd, check=True)
        
        drive_target = f"/content/drive/My Drive/{folder_name}/{output_name}"
        shutil.copy(output_name, drive_target)
        shutil.rmtree("READY_TO_MERGE")
        os.makedirs("READY_TO_MERGE")
        
        print(f"🎉 BÜYÜK FİNAL: {drive_target}")
        return jsonify({"status": "success", "merged_file": drive_target}), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(port=port)