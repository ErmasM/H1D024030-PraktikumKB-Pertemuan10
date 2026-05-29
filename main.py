import random
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import scrolledtext

# data barang: (nama, keuntungan, ukuran)
barang = [
    ("Barang1", 10, 5),
    ("Barang2", 40, 4),
    ("Barang3", 30, 6),
    ("Barang4", 50, 3),
    ("Barang5", 35, 7)
]
kapasitas_tas = 15 # ukuran maksimal gudang

# fungsi untuk menghitung nilai fitness
def hitung_fitness(kromosom, barang, kapasitas_tas):
    total_harga = 0
    total_bobot = 0
    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_harga += barang[i][1]
            total_bobot += barang[i][2]
            
    if total_bobot > kapasitas_tas:
        return 0 # penalti kalau melebihi kapasitas
    return total_harga

# fungsi tournament selection (dari digit NIM 3)
def tournament_selection(populasi, fitness_populasi, k=3):
    if len(populasi) < k:
        k = len(populasi)
    peserta_indices = random.sample(range(len(populasi)), k)
    peserta = [(populasi[i], fitness_populasi[i], i) for i in peserta_indices]
    peserta.sort(key=lambda x: x[1], reverse=True)
    return peserta[0][0], peserta[0][2]

# one-point crossover (dari digit NIM 0)
def one_point_crossover(parent1, parent2):
    titik_potong = random.randint(1, len(parent1)-1)
    anak1 = parent1[:titik_potong] + parent2[titik_potong:]
    anak2 = parent2[:titik_potong] + parent1[titik_potong:]
    return anak1, anak2

# swap mutation (jumlah 3+0 = 3)
def swap_mutation(kromosom):
    kromosom = list(kromosom) 
    posisi1, posisi2 = random.sample(range(len(kromosom)), 2)
    kromosom[posisi1], kromosom[posisi2] = kromosom[posisi2], kromosom[posisi1]
    return kromosom

# fungsi utama buat jalanin algoritma genetika
def jalankan_ga():
    # bersihin teks area
    text_area.delete(1.0, tk.END)
    text_area.insert(tk.END, "Memproses...\n\n")
    
    jumlah_generasi = 50
    jumlah_populasi = 10
    prob_crossover = 0.8
    prob_mutasi = 0.1
    jumlah_gen = len(barang)

    # inisialisasi populasi
    populasi = []
    for i in range(jumlah_populasi):
        kromosom = [random.randint(0, 1) for _ in range(jumlah_gen)]
        populasi.append(kromosom)

    best_fitness_list = []
    best_individu = None
    best_fitness_overall = 0

    # proses generasi
    for generasi in range(jumlah_generasi):
        fitness_populasi = [hitung_fitness(individu, barang, kapasitas_tas) for individu in populasi]
        
        best_fitness = max(fitness_populasi)
        best_fitness_list.append(best_fitness)
        
        if best_fitness > best_fitness_overall:
            best_fitness_overall = best_fitness
            index_best = fitness_populasi.index(best_fitness)
            best_individu = populasi[index_best]
            
        new_populasi = []
        
        # bentuk populasi baru
        while len(new_populasi) < jumlah_populasi:
            parent1, _ = tournament_selection(populasi, fitness_populasi)
            parent2, _ = tournament_selection(populasi, fitness_populasi)
            
            if random.random() < prob_crossover:
                anak1, anak2 = one_point_crossover(parent1, parent2)
            else:
                anak1, anak2 = parent1[:], parent2[:]
                
            if random.random() < prob_mutasi:
                anak1 = swap_mutation(anak1)
            if random.random() < prob_mutasi:
                anak2 = swap_mutation(anak2)
                
            new_populasi.extend([anak1, anak2])
            
        populasi = new_populasi[:jumlah_populasi]

    # nampilin hasil di gui
    selected_items = [barang[i][0] for i in range(len(best_individu)) if best_individu[i] == 1]
    selected_value = hitung_fitness(best_individu, barang, kapasitas_tas)
    selected_weight = sum([barang[i][2] for i in range(len(best_individu)) if best_individu[i] == 1])
    
    text_area.insert(tk.END, "=== Hasil Terbaik ===\n")
    text_area.insert(tk.END, f"Kromosom: {best_individu}\n")
    text_area.insert(tk.END, f"Fitness: {selected_value}\n")
    text_area.insert(tk.END, f"Bobot: {selected_weight}\n\n")
    
    text_area.insert(tk.END, "Barang yg dipilih:\n")
    for item in selected_items:
        text_area.insert(tk.END, f" - {item}\n")

    # nampilin grafik
    plt.figure(figsize=(10, 5))
    plt.plot(range(1, jumlah_generasi+1), best_fitness_list, color='blue')
    plt.title('Perkembangan Fitness')
    plt.xlabel('Generasi')
    plt.ylabel('Fitness')
    plt.grid(True)
    plt.show()

# setup gui tkinter
root = tk.Tk()
root.title("Praktikum 10")
root.geometry("450x400")

label_title = tk.Label(root, text="Knapsack GA", font=("Arial", 12, "bold"))
label_title.pack(pady=10)

btn_run = tk.Button(root, text="Jalankan Program", command=jalankan_ga, bg="lightgray")
btn_run.pack(pady=5)

text_area = scrolledtext.ScrolledText(root, width=50, height=15)
text_area.pack(pady=10)

root.mainloop()