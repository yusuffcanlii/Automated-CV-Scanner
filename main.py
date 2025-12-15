import os
import random

CV_FOLDER = "candidate_cvs"
REQUIRED_KEYWORDS = ["C++", "Python", "English"]

def generate_fake_cvs():
    if not os.path.exists(CV_FOLDER):
        os.makedirs(CV_FOLDER)
        print(f"📂 '{CV_FOLDER}' klasörü oluşturuldu.")
    
    skills_pool = ["Java", "C++", "Python", "HTML", "CSS", "English", "Turkish", "SQL", "Excel"]
    names = ["Ahmet", "Mehmet", "Ayse", "Fatma", "John", "Kasia", "Tomasz", "Yusuf"]
    
    print("⚙️  Rastgele CV'ler oluşturuluyor...")
    for i in range(1, 21): 
        filename = f"{CV_FOLDER}/cv_{i}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            name = random.choice(names)
            skills = random.sample(skills_pool, 3) 
            content = f"Name: {name}\nRole: Developer\nSkills: {', '.join(skills)}\nExperience: 2 Years"
            f.write(content)
    print("✅ 20 adet test CV'si oluşturuldu.\n")


def scan_cvs():
    print(f"🔍 Şu kelimeler aranıyor: {REQUIRED_KEYWORDS}")
    print("-" * 40)
    
    files = os.listdir(CV_FOLDER)
    found_candidates = []

    for file in files:
        if file.endswith(".txt"):
            path = os.path.join(CV_FOLDER, file)
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
                
                
                matches = [key for key in REQUIRED_KEYWORDS if key in content]
                
                if matches:
                    found_candidates.append((file, matches))

    return found_candidates


if __name__ == "__main__":
    generate_fake_cvs()
    
    results = scan_cvs()
    
    print(f"🚀 TOPLAM {len(results)} ADAY BULUNDU:\n")
    for cv, skills in results:
        print(f"📄 {cv} -> Bulunan Yetenekler: {skills}")
        
    print("\n✅ Tarama Tamamlandı. İK Departmanı için hazır!")