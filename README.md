#  AI ANİMASYONLU DERS VİDEOSU OLUŞTURUCU (MANIM + N8N + COLAB)

Bu proje, biyoloji, matematik veya fizik gibi ders konularını içeren PDF dosyalarını okur, yapay zeka (LLM) kullanarak içeriği analiz eder ve her sahnesi detaylı animasyon ve görsellerle zenginleştirilmiş, montajlanmaya hazır video parçacıkları üretir.

Manim kütüphanesini kullanarak eğitim videoları hazırlama sürecini tamamen otomatikleştirir


## ⚙️ Kurulum Rehberi (5 Adım)

Projenin çalışması için 3 ana bileşenin (n8n, Colab/Python ve Ngrok) kurulması gerekir.

### ADIM 1: GİZLİ ANAHTARINIZI HAZIRLAYIN 🔑

Bu projenin çalışması için sadece Ngrok Token'ına ihtiyacınız vardır. (API Key'ler n8n'de yönetilir.)

1.  **Ngrok Token:** Ngrok hesabınızdan aldığınız token'ı kopyalayın.
2.  **Colab Secrets'e Ekleyin:** Google Colab'da sol menüdeki **Anahtar (🔑)** simgesine tıklayın ve **`NGROK_TOKEN`** adında yeni bir sır (Secret) ekleyerek değerine Ngrok anahtarınızı yapıştırın.

### ADIM 2: N8N AKIŞINI YÜKLEME (JSON)

1.  **n8n'i Açın:** Kendi n8n sunucunuzu (veya Cloud) başlatın.
2.  **Import (İçe Aktar):** Bu depodan indirdiğiniz **`n8n_video_creator.json`** dosyasını n8n arayüzüne sürükleyip bırakın veya "Import" butonunu kullanarak yükleyin.
3.  **AI Modeli Bağlama:** Akışta kırmızı yanan **AI Model** düğümlerine tıklayın ve "Credential" kısmından daha önce kaydettiğiniz **Gemini** veya **kullanmak istediğiniz başka bir modelin** bağlantısını seçin.

### ADIM 3: PYTHON SUNUCUSUNU BAŞLATMA (COLAB)

1.  **Colab'ı Açın:** [Google Colab](https://colab.research.google.com/) adresinde yeni bir not defteri açın.
2.  **Kodu Yapıştırın:** Bu depodan indirdiğiniz **`colab_server.py`** dosyasındaki tüm kodu Colab hücresine yapıştırın.
3.  **Çalıştırın:** Kodu çalıştırın (▶️). Kurulum tamamlandığında konsolda **YENİ Ngrok linki** görünecektir.
    * Örn: `https://yeni-link-abc.ngrok-free.dev`

### ADIM 4: N8N VE COLAB'I BAĞLAMA 🔗

1.  **n8n'e Dönün:** Yüklü iş akışınıza geri dönün.
2.  **Render Linkini Güncelleme:** `HTTP Request (Render)` düğmesine tıklayın. URL kısmını, Colab'dan kopyaladığınız yeni link ile güncelleyin:
    * **URL:** `https://yeni-link-abc.ngrok-free.dev/video-yapy`
3.  **Birleştirme Linkini Güncelleme:** `HTTP Request (Birleştir)` düğmesine tıklayın. URL kısmını aynı linkle güncelleyin:
    * **URL:** `https://yeni-link-abc.ngrok-free.dev/birlestir`

### ADIM 5: PROJEYİ BAŞLATMA 🔥

1.  **PDF Yükleme:** İş akışının başındaki `Read/Write Files from Disk` düğmesine tıklayın ve işlemek istediğiniz PDF dosyasını yükleyin/yolunu belirtin.
2.  **Execute Workflow** butonuna basarak tüm süreci başlatın.

**Sonuç:** Colab sunucusu videoları render edecek, n8n döngüyü tamamlayacak ve Google Drive'ınızda `Ders_Anlatimi_xxxxx` adında yeni bir klasör oluşup tüm videoları ve final montajı oraya kaydedecektir.




**********************************************************************************************************************************************************************************************************************************************************

ENGLISH





AI ANIMATED LECTURE VIDEO CREATOR (MANIM + N8N + COLAB)
This project reads PDF lecture notes, analyzes the content using AI (LLM), and produces video segments ready for assembly, each enriched with detailed animations and visuals created using the Manim library.
It fully automates the process of creating professional educational videos

Setup Guide (5 Steps)
The project requires three main components (n8n, Colab/Python, and Ngrok) to be configured.

STEP 1: PREPARE YOUR SECRET KEY 🔑
To maintain security, the Ngrok Token must be stored securely outside of your code.

Get Your Ngrok Token: Copy your personal Ngrok token from your Ngrok account dashboard.

Add to Colab Secrets: Open a new or existing Google Colab notebook. In the left-hand menu, click the Key (🔑) icon. Add a new secret named NGROK_TOKEN (in all caps) and paste your token as the value.

STEP 2: LOAD THE N8N WORKFLOW
Open n8n: Launch your n8n instance (self-hosted or cloud).

Import: Drag and drop the downloaded n8n_video_creator.json file onto the n8n canvas, or use the "Import" button.

Connect AI Model: Click on the red-highlighted AI Model nodes (the language models linked to the Agents). In the Credential section, select the newly created Gemini (or other model) connection you defined in your n8n Credentials menu.

STEP 3: START THE PYTHON SERVER (COLAB)
Open Colab: Open a new Colab notebook.

Paste Code: Paste the entire Python code from the colab_server.py file into the Colab cell.

Run: Click the Run (▶️) button. (The initial setup/LaTeX installation may take 2-3 minutes).

Copy the Link: Once running, the console will display the NEW Ngrok link. Copy this entire link (e.g., https://new-link-abc.ngrok-free.dev). This link changes every time you restart Colab.

STEP 4: CONNECT N8N AND COLAB 🔗
You must update the external server links in n8n with the NEW Ngrok address you copied in Step 3.

Update Render Link: In n8n, click the HTTP Request (Render) node. Replace the placeholder URL with your new link:

URL: https://your-new-link.ngrok-free.dev/video-yapy

Update Merge Link: Click the HTTP Request (Birleştir) node. Update the URL:

URL: https://your-new-link.ngrok-free.dev/birlestir

STEP 5: LAUNCH THE FACTORY 🔥
Load PDF: Click the Read/Write Files from Disk node and upload or specify the path to your target PDF file (konu.pdf).

Execute: Click the "Execute Workflow" button to start the process.
