import random
import matplotlib.pyplot as plt


barang = [
    ("Barang1", 10, 5),
    ("Barang2", 40, 4),
    ("Barang3", 30, 6),
    ("Barang4", 50, 3),
    ("Barang5", 35, 7)
]

kapasitas_tas = 15


def inisialisasi_populasi(jumlah_populasi, jumlah_gen):

    populasi = []

    for _ in range(jumlah_populasi):

        individu = [
            random.randint(0, 1)
            for _ in range(jumlah_gen)
        ]

        populasi.append(individu)

    return populasi


def hitung_fitness(kromosom):

    total_keuntungan = 0
    total_bobot = 0

    for i in range(len(kromosom)):

        if kromosom[i] == 1:

            total_keuntungan += barang[i][1]
            total_bobot += barang[i][2]

    if total_bobot > kapasitas_tas:
        return 0

    return total_keuntungan


def tournament_selection(
    populasi,
    fitness_populasi,
    k=3
):

    peserta_index = random.sample(
        range(len(populasi)),
        k
    )

    peserta = [
        (
            populasi[i],
            fitness_populasi[i]
        )
        for i in peserta_index
    ]

    peserta.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return peserta[0][0]


def uniform_crossover(parent1, parent2):

    anak1 = []
    anak2 = []

    for i in range(len(parent1)):

        if random.random() < 0.5:

            anak1.append(parent1[i])
            anak2.append(parent2[i])

        else:

            anak1.append(parent2[i])
            anak2.append(parent1[i])

    return anak1, anak2


def uniform_mutation(
    kromosom,
    mutation_rate=0.1
):

    for i in range(len(kromosom)):

        if random.random() < mutation_rate:

            kromosom[i] = 1 - kromosom[i]

    return kromosom


def run_ga():

    jumlah_generasi = 50
    jumlah_populasi = 20

    prob_crossover = 0.7
    prob_mutasi = 0.1

    jumlah_gen = len(barang)

    populasi = inisialisasi_populasi(
        jumlah_populasi,
        jumlah_gen
    )

    best_fitness_list = []

    best_individu = None
    best_fitness = 0

    for generasi in range(jumlah_generasi):

        fitness_populasi = [
            hitung_fitness(individu)
            for individu in populasi
        ]

        best_generasi = max(
            fitness_populasi
        )

        best_fitness_list.append(
            best_generasi
        )

        if best_generasi > best_fitness:

            best_fitness = best_generasi

            index_best = fitness_populasi.index(
                best_generasi
            )

            best_individu = populasi[index_best]

        new_populasi = []

        while len(new_populasi) < jumlah_populasi:

            parent1 = tournament_selection(
                populasi,
                fitness_populasi
            )

            parent2 = tournament_selection(
                populasi,
                fitness_populasi
            )

            if random.random() < prob_crossover:

                anak1, anak2 = uniform_crossover(
                    parent1,
                    parent2
                )

            else:

                anak1, anak2 = (
                    parent1[:],
                    parent2[:]
                )

            if random.random() < prob_mutasi:

                anak1 = uniform_mutation(
                    anak1
                )

            if random.random() < prob_mutasi:

                anak2 = uniform_mutation(
                    anak2
                )

            new_populasi.extend([
                anak1,
                anak2
            ])

        populasi = new_populasi[
            :jumlah_populasi
        ]

    plt.plot(best_fitness_list)

    plt.title(
        "Perkembangan Fitness"
    )

    plt.xlabel("Generasi")
    plt.ylabel("Fitness")

    plt.grid(True)

    plt.show()

    print(
        "Fitness Terbaik:",
        best_fitness
    )

    total_bobot = 0

    print("Barang Terpilih:")

    for i in range(len(best_individu)):

        if best_individu[i] == 1:

            print("-", barang[i][0])

            total_bobot += barang[i][2]

    print("Total Bobot:", total_bobot)


run_ga()